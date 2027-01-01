"""Evaluate the frozen trusted release on an independently collected URL dataset.
No URL is visited. Only aggregate metrics are written. No fitting or threshold selection.
"""
import argparse, hashlib, json, sys, importlib.metadata
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser(); p.add_argument('csv',type=Path,help='Extracted LegitPhish v2 CSV'); p.add_argument('--out',type=Path,default=ROOT/'validation'/'legitphish-v2.json'); a=p.parse_args()
    import joblib, pandas as pd, numpy as np
    from ucimlrepo import fetch_ucirepo
    from sklearn.metrics import confusion_matrix, roc_auc_score, average_precision_score, balanced_accuracy_score, accuracy_score, f1_score, brier_score_loss
    from dataforge_ml.data import url_features, norm, binary, _extractor
    manifest=json.loads((ROOT/'models/manifest.json').read_text())
    for k,v in manifest['environment'].items():
        if k!='python' and importlib.metadata.version(k)!=v: raise SystemExit(f'{k} must match model environment: {v}')
    for name in ['phishing/pipeline.joblib','phishing/schema.json']:
        if sha(ROOT/'models'/name)!=manifest['files'][name]: raise SystemExit('Artifact hash mismatch; refusing to load')
    raw=pd.read_csv(a.csv); raw.columns=[norm(x) for x in raw.columns]
    if raw.columns.duplicated().any(): raise SystemExit('Duplicate normalized columns')
    label=next((c for c in ('classlabel','class_label','label') if c in raw),None)
    if label is None or 'url' not in raw: raise SystemExit('Expected URL and ClassLabel/Label columns from LegitPhish v2')
    if len(raw)<90000: raise SystemExit('Expected the complete LegitPhish dataset, not a small subset')
    def group(value):
        try:
            s=str(value).strip(); u=urlsplit(s if '://' in s else 'http://'+s); host=(u.hostname or '').lower().rstrip('.')
            if u.scheme.lower() not in ('http','https') or not host or any(c.isspace() for c in u.netloc): return None
            return _extractor()(host).top_domain_under_public_suffix or host
        except ValueError: return None
    # Exclude ALL source domains, conservatively including unused source and held-out rows.
    original=fetch_ucirepo(id=967).data.original; original.columns=[norm(x) for x in original.columns]
    if len(original)!=235795 or 'url' not in original: raise SystemExit('Unexpected original UCI dataset revision; review before proceeding')
    source_domains={g for v in original.url.dropna() if (g:=group(v))}
    print('UCI source domain index prepared:',len(source_domains),flush=True)
    frame=raw[['url',label]].dropna().copy(); frame['url']=frame.url.astype(str).str.strip(); frame['y']=1-binary(frame[label]); frame=frame[frame.url.ne('')]
    counts={'raw':len(raw),'nonmissing':len(frame)}
    frame=frame[frame.groupby('url').y.transform('nunique').eq(1) & ~frame.url.duplicated()].copy(); counts['deduplicated']=len(frame)
    frame['domain']=frame.url.map(group); frame=frame[frame.domain.notna()].copy(); counts['valid_urls']=len(frame)
    frame=frame[~frame.domain.isin(source_domains)].copy(); counts['source_domain_disjoint']=len(frame)
    if frame.y.nunique()!=2: raise SystemExit('Both classes required after overlap removal')
    feats=[url_features(v)[0] for v in frame.url]
    if any(v is None for v in feats): raise SystemExit('Unexpected feature extraction failure')
    schema=json.loads((ROOT/'models/phishing/schema.json').read_text()); X=pd.DataFrame(feats)
    if set(X.columns)!=set(schema): raise SystemExit('Feature schema mismatch')
    model=joblib.load(ROOT/'models/phishing/pipeline.joblib')
    if list(model.classes_)!=[0,1]: raise SystemExit('Unexpected class ordering')
    y=frame.y.to_numpy(); prob=model.predict_proba(X[list(schema)])[:,1]; pred=(prob>=.5).astype(int)
    def summarize(mask):
        yy=y[mask]; pp=prob[mask]; zz=pred[mask]; tn,fp,fn,tp=confusion_matrix(yy,zz,labels=[0,1]).ravel().tolist()
        return {'rows':int(len(yy)),'negative':int(tn+fp),'positive':int(fn+tp),'confusion_matrix':[[tn,fp],[fn,tp]],'false_positive_rate':fp/(tn+fp) if tn+fp else None,'recall':tp/(fn+tp) if fn+tp else None,'accuracy':float(accuracy_score(yy,zz)) if len(yy) else None,'f1':float(f1_score(yy,zz,zero_division=0)) if len(yy) else None,'balanced_accuracy':float(balanced_accuracy_score(yy,zz)) if len(set(yy))==2 else None,'average_precision':float(average_precision_score(yy,pp)) if len(set(yy))==2 else None,'roc_auc':float(roc_auc_score(yy,pp)) if len(set(yy))==2 else None,'brier_score':float(brier_score_loss(yy,pp)) if len(yy) else None}
    report={'dataset':'LegitPhish v2','doi':'10.17632/hx4m73v2sf.2','source':'https://data.mendeley.com/datasets/hx4m73v2sf/2','license':'CC BY 4.0','csv_sha256':sha(a.csv),'model_sha256':manifest['files']['phishing/pipeline.joblib'],'threshold':.5,'counts':counts,'unique_external_domains':int(frame.domain.nunique()),'overall':summarize(np.ones(len(y),dtype=bool)),'https_only':summarize(X.https.to_numpy()==1),'non_https':summarize(X.https.to_numpy()==0),'limitations':['Source-domain exclusion does not prove source independence or current website safety.','Dataset label quality, collection methods and class mix may differ from real traffic.','No training or threshold tuning performed.','Only lexical features; no URLs visited or exported.']}
    a.out.parent.mkdir(parents=True,exist_ok=True); a.out.write_text(json.dumps(report,indent=2,allow_nan=False),encoding='utf-8'); print(json.dumps(report,indent=2,allow_nan=False)); print('Saved:',a.out)
if __name__=='__main__': main()
