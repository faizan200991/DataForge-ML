"""Command-line stages shared by Colab and local execution."""
import argparse
import json
import shutil
import sys
from pathlib import Path
import importlib.metadata as md
from .data import SPECS, fetch_and_split
from .engine import train_one
from .plots import eda, evaluate

def main():
    p=argparse.ArgumentParser(); p.add_argument('stage',choices=['prepare','eda','train','export']); p.add_argument('--root',default='workspace'); p.add_argument('--datasets',nargs='+',choices=list(SPECS),default=list(SPECS)); p.add_argument('--phishing-cap',type=int,default=60000); p.add_argument('--jobs',type=int,default=2); p.add_argument('--no-tune',action='store_true'); a=p.parse_args()
    root=Path(a.root).resolve(); root.mkdir(parents=True,exist_ok=True); data=root/'data'; artifacts=root/'artifacts'; artifacts.mkdir(exist_ok=True)
    if a.stage=='prepare':
        for k in a.datasets:
            # Reset stale results for this benchmark when the split is regenerated.
            if (artifacts/k).exists(): shutil.rmtree(artifacts/k)
            print(json.dumps(fetch_and_split(k,data,a.phishing_cap),indent=2),flush=True)
    elif a.stage=='eda':
        for k in a.datasets: eda(data/k,artifacts/k/'eda')
    elif a.stage=='train':
        for k in a.datasets: train_one(data/k,artifacts/k,tune=not a.no_tune,jobs=a.jobs)
    else:
        report=root/'report_export'; models=root/'model_export'
        for d in [report,models]:
            if d.exists(): shutil.rmtree(d)
            d.mkdir()
        summary=[]
        for k in a.datasets:
            out=artifacts/k; m=evaluate(data/k,out)
            shutil.copy2(data/k/'dataset.json',out/'dataset.json')
            shutil.copytree(out,report/k,ignore=shutil.ignore_patterns('*.joblib','*.pkl'))
            (models/k).mkdir();
            for name in ['pipeline.joblib','schema.json','selection.json','test_metrics.json','dataset.json']: shutil.copy2(out/name,models/k/name)
            summary.append({'dataset':k,**json.loads((out/'selection.json').read_text()),**m})
        env={n:md.version(n) for n in ['numpy','pandas','scikit-learn','joblib','tldextract','ucimlrepo','matplotlib','seaborn']}; env['python']=sys.version
        for d in [report,models]:
            (d/'environment.json').write_text(json.dumps(env,indent=2)); (d/'summary.json').write_text(json.dumps(summary,indent=2))
        for name,d in [('dataforge-results',report),('dataforge-models',models)]: print(shutil.make_archive(str(root/name),'zip',d),flush=True)
if __name__=='__main__': main()
