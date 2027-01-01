"""Local demonstration API. Only use model artifacts you generated and trust."""
import hashlib
import json
import logging
from time import perf_counter
import os
from pathlib import Path
from functools import lru_cache
import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, StrictFloat, StrictInt, StrictStr
from .data import SPECS, url_features
app=FastAPI(title='DataForge ML',version='0.2.0')
ROOT=Path(os.environ.get('DATAFORGE_MODELS','models')).resolve()
MODEL_ARTIFACTS = {
    'phishing': ('phishing/pipeline.joblib', 'phishing/schema.json'),
    'shoppers': ('shoppers/pipeline.joblib', 'shoppers/schema.json'),
    'maintenance': ('maintenance/pipeline.joblib', 'maintenance/schema.json'),
    'credit': ('credit/pipeline.joblib', 'credit/schema.json'),
}

class BoundedBody:
    """Reject oversized prediction bodies before JSON parsing."""
    def __init__(self, app, max_bytes=262144):
        self.app, self.max_bytes = app, max_bytes

    async def __call__(self, scope, receive, send):
        if scope['type'] != 'http' or scope['method'] != 'POST':
            return await self.app(scope, receive, send)
        body = bytearray()
        while True:
            message = await receive()
            if message['type'] == 'http.disconnect':
                return
            body.extend(message.get('body', b''))
            if len(body) > self.max_bytes:
                await send({'type': 'http.response.start', 'status': 413, 'headers': [(b'content-type', b'application/json')]})
                await send({'type': 'http.response.body', 'body': b'{"detail":"Request body too large"}'})
                return
            if not message.get('more_body', False):
                break
        async def replay():
            nonlocal body
            if body is not None:
                data, body = bytes(body), None
                return {'type': 'http.request', 'body': data, 'more_body': False}
            return await receive()
        return await self.app(scope, replay, send)


request_logger = logging.getLogger('uvicorn.error.dataforge')


class RequestMetrics:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope['type'] != 'http':
            return await self.app(scope, receive, send)

        started = perf_counter()
        status = 500

        async def observe(message):
            nonlocal status
            if message['type'] == 'http.response.start':
                status = message['status']
            await send(message)

        try:
            await self.app(scope, receive, observe)
        finally:
            method = scope['method']
            if method not in {'GET', 'HEAD', 'POST', 'PUT', 'DELETE', 'PATCH', 'OPTIONS', 'TRACE', 'CONNECT'}:
                method = 'OTHER'
            request_logger.info(json.dumps({
                'method': method,
                'route': getattr(scope.get('route'), 'path', None) or 'unmatched',
                'status': status,
                'duration_ms': round((perf_counter() - started) * 1000, 3),
            }))


app.add_middleware(BoundedBody)
# Wrap the body limit so early rejections are measured too.
app.add_middleware(RequestMetrics)


class Prediction(BaseModel):
    features: dict[str,StrictFloat|StrictInt|StrictStr|None]
class URLPrediction(BaseModel):
    url: str = Field(min_length=1,max_length=8192)
class URLBatchPrediction(BaseModel):
    rows: list[URLPrediction] = Field(min_length=1,max_length=100)
class BatchPrediction(BaseModel):
    rows: list[Prediction] = Field(min_length=1,max_length=100)
@lru_cache(maxsize=4)
def load(key):
    if key not in SPECS: raise HTTPException(404,'Model not installed')
    try:
        manifest=json.loads((ROOT/'manifest.json').read_text())
        pipeline_relative,schema_relative=MODEL_ARTIFACTS[key]
        pipeline_path=ROOT/pipeline_relative
        schema_path=ROOT/schema_relative
        for relative,path in ((pipeline_relative,pipeline_path),(schema_relative,schema_path)):
            expected=manifest['files'][relative]
            digest=hashlib.sha256()
            with path.open('rb') as artifact:
                for chunk in iter(lambda:artifact.read(1024*1024),b''):
                    digest.update(chunk)
            if digest.hexdigest()!=expected: raise ValueError('Artifact checksum mismatch')
        schema=json.loads(schema_path.read_text())
        if not isinstance(schema,dict) or not schema or any(
                not isinstance(name,str) or not isinstance(field,dict) or field.get('kind') not in {'number','category'}
                for name,field in schema.items()):
            raise ValueError('Invalid feature schema')
        expected_classes=manifest['classes'][key]
        if expected_classes!=[0,1]: raise ValueError('Invalid class metadata')
        model=joblib.load(pipeline_path)
        if list(model.classes_)!=expected_classes: raise ValueError('Unexpected class ordering')
        if list(model.feature_names_in_)!=list(schema): raise ValueError('Feature schema mismatch')
        return model,schema
    except Exception as exc:
        raise HTTPException(503,'Model artifacts missing or incompatible') from exc
@app.get('/health')
def health(): return {'status':'ok'}
@app.get('/ready')
def ready():
    for key in SPECS:
        load(key)
    return {'status':'ready', 'models':len(SPECS)}
@app.get('/models')
def models(): return [k for k in SPECS if (ROOT/k/'pipeline.joblib').is_file()]
@app.get('/models/{key}/schema')
def schema(key:str): return load(key)[1]
@app.get('/models/{key}/metrics')
def metrics(key:str):
    load(key); return json.loads((ROOT/key/'test_metrics.json').read_text())
def predict_features(key,features):
    model,schema=load(key)
    if set(features)!=set(schema): raise HTTPException(422,{'missing':sorted(set(schema)-set(features)),'extra':sorted(set(features)-set(schema))})
    row={}
    for c,v in features.items():
        if v is None: row[c]=np.nan
        elif schema[c]['kind']=='number':
            if isinstance(v,bool) or not isinstance(v,(int,float)) or not np.isfinite(v): raise HTTPException(422,f'{c} must be a finite number')
            row[c]=float(v)
        elif not isinstance(v,str): raise HTTPException(422,f'{c} must be a string')
        else: row[c]=v
    p=float(model.predict_proba(pd.DataFrame([row],columns=list(schema)))[:,1][0]); return {'model':key,'positive_class':SPECS[key]['positive'],'score':p,'prediction':int(p>=.5),'threshold':.5,'notice':('Educational only; external false-positive rate 89.45% (246/275 legitimate URLs). Do not use for URL safety decisions; score not necessarily calibrated.' if key=='phishing' else 'Educational benchmark; score not necessarily calibrated.')}
@app.post('/models/{key}/predict')
def predict(key:str,body:Prediction): return predict_features(key,body.features)
@app.post('/phishing/predict-url')
def phishing(body:URLPrediction):
    if len(body.url)>8192: raise HTTPException(422,'URL too long')
    from urllib.parse import urlsplit
    try:
        parsed=urlsplit(body.url.strip() if '://' in body.url else 'http://'+body.url.strip())
        if parsed.scheme.lower() not in ('http','https') or not parsed.hostname or any(c.isspace() for c in parsed.netloc):
            raise ValueError('Invalid HTTP(S) URL')
    except ValueError as exc:
        raise HTTPException(422,'Invalid HTTP(S) URL') from exc
    f,_=url_features(body.url)
    if f is None: raise HTTPException(422,'Invalid URL')
    return predict_features('phishing',f)

@app.post('/phishing/predict-url/batch')
def phishing_batch(body:URLBatchPrediction):
    return {'model':'phishing','results':[phishing(row) for row in body.rows]}

@app.post('/models/{key}/predict/batch')
def batch(key:str,body:BatchPrediction):
    return {'model':key,'results':[predict_features(key,row.features) for row in body.rows]}

# Serve the static dashboard and live playground from the same local origin.
STUDIO=Path(__file__).resolve().parent.parent/'docs'
if (STUDIO/'index.html').is_file():
    @app.get('/',include_in_schema=False)
    def home(): return RedirectResponse('/studio/')
    app.mount('/studio',StaticFiles(directory=STUDIO,html=True),name='studio')
