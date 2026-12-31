"""Local demonstration API. Only use model artifacts you generated and trust."""
import json
import os
from pathlib import Path
from functools import lru_cache
import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .data import SPECS, url_features
app=FastAPI(title='DataForge ML',version='0.1.0')
ROOT=Path(os.environ.get('DATAFORGE_MODELS','models')).resolve()
class Prediction(BaseModel):
    features: dict[str,float|str|None]
class URLPrediction(BaseModel):
    url: str
@lru_cache(maxsize=4)
def load(key):
    if key not in SPECS or not (ROOT/key/'pipeline.joblib').is_file(): raise HTTPException(404,'Model not installed')
    d=ROOT/key; return joblib.load(d/'pipeline.joblib'),json.loads((d/'schema.json').read_text())
@app.get('/health')
def health(): return {'status':'ok'}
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
    p=float(model.predict_proba(pd.DataFrame([row],columns=list(schema)))[:,1][0]); return {'model':key,'positive_class':SPECS[key]['positive'],'score':p,'prediction':int(p>=.5),'threshold':.5,'notice':'Educational benchmark; score not necessarily calibrated.'}
@app.post('/models/{key}/predict')
def predict(key:str,body:Prediction): return predict_features(key,body.features)
@app.post('/phishing/predict-url')
def phishing(body:URLPrediction):
    if len(body.url)>8192: raise HTTPException(422,'URL too long')
    f,_=url_features(body.url)
    if f is None: raise HTTPException(422,'Invalid URL')
    return predict_features('phishing',f)
