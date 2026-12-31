from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
from sklearn.metrics import RocCurveDisplay, PrecisionRecallDisplay, ConfusionMatrixDisplay
from sklearn.inspection import permutation_importance
from .engine import score
from .data import SEED

def save(fig,path):
    fig.tight_layout(); fig.savefig(path,dpi=150,bbox_inches='tight'); plt.close(fig)

def eda(data_dir,out):
    data_dir=Path(data_dir); out=Path(out); out.mkdir(parents=True,exist_ok=True)
    d=pd.read_pickle(data_dir/'train.pkl'); X,y=d['X'],d['y']
    profile=pd.DataFrame({'dtype':X.dtypes.astype(str),'missing':X.isna().sum(),'unique':X.nunique()}); profile.to_csv(out/'feature_profile.csv')
    fig,ax=plt.subplots(figsize=(6,4)); y.value_counts().sort_index().plot.bar(ax=ax,color=['#64748b','#0d9488']); ax.set(title='Training class distribution',xlabel='Class (1 = positive)',ylabel='Rows'); save(fig,out/'class_balance.png')
    fig,ax=plt.subplots(figsize=(9,4)); X.isna().mean().sort_values(ascending=False).head(20).mul(100).plot.bar(ax=ax); ax.set(ylabel='Missing (%)',title='Training missing values'); save(fig,out/'missing_values.png')
    num=X.select_dtypes(include='number'); n=num.columns[:18]; corr=num[n].corr();
    if len(n):
        fig,ax=plt.subplots(figsize=(10,8)); sns.heatmap(corr,cmap='vlag',center=0,ax=ax); ax.set_title('Training feature correlations'); save(fig,out/'correlations.png')
        cols=list(n[:6]); fig,axs=plt.subplots(2,3,figsize=(12,7));
        for ax,c in zip(axs.flat,cols): ax.hist(num[c].dropna(),bins=30,color='#2563eb'); ax.set_title(c)
        for ax in list(axs.flat)[len(cols):]: ax.set_visible(False)
        save(fig,out/'distributions.png')

def evaluate(data_dir,out):
    data_dir=Path(data_dir); out=Path(out)
    d=pd.read_pickle(data_dir/'test.pkl'); X,y=d['X'],d['y']; model=joblib.load(out/'pipeline.joblib')
    p=model.predict_proba(X)[:,1]; m=score(y,p); m['test_rows']=len(y); m['positive_prevalence']=float(y.mean()); m['dummy_test_average_precision']=float(y.mean()); (out/'test_metrics.json').write_text(json.dumps(m,indent=2))
    fig,ax=plt.subplots(figsize=(6,5)); RocCurveDisplay.from_predictions(y,p,ax=ax); save(fig,out/'roc.png')
    fig,ax=plt.subplots(figsize=(6,5)); PrecisionRecallDisplay.from_predictions(y,p,ax=ax); save(fig,out/'precision_recall.png')
    fig,ax=plt.subplots(figsize=(5,4)); ConfusionMatrixDisplay(np.array(m['confusion_matrix']),display_labels=[0,1]).plot(ax=ax,colorbar=False); save(fig,out/'confusion_matrix.png')
    board=pd.read_csv(out/'leaderboard.csv').sort_values('cv_average_precision'); fig,ax=plt.subplots(figsize=(8,4)); ax.barh(board.model,board.cv_average_precision,xerr=board.cv_ap_std,color='#2563eb'); ax.set(xlim=(0,1.05),xlabel='CV average precision',title='Training-only model comparison'); save(fig,out/'model_comparison.png')
    # Permutation importance is model-agnostic; evaluated on a bounded held-out sample.
    ix=X.sample(min(3000,len(X)),random_state=SEED).index; imp=permutation_importance(model,X.loc[ix],y.loc[ix],scoring='average_precision',n_repeats=3,random_state=SEED,n_jobs=2)
    importance=pd.DataFrame({'feature':X.columns,'importance_mean':imp.importances_mean,'importance_std':imp.importances_std}).sort_values('importance_mean',ascending=False); importance.to_csv(out/'permutation_importance.csv',index=False)
    top=importance.head(15).sort_values('importance_mean'); fig,ax=plt.subplots(figsize=(8,5)); ax.barh(top.feature,top.importance_mean,xerr=top.importance_std,color='#0d9488'); ax.set(xlabel='Decrease in average precision',title='Held-out permutation importance'); save(fig,out/'feature_importance.png')
    # A public inference example from training data is deliberately not exported; only schema.
    train=pd.read_pickle(data_dir/'train.pkl')['X']; schema={c:{'kind':'number' if pd.api.types.is_numeric_dtype(train[c]) else 'category','nullable':True} for c in train.columns}; (out/'schema.json').write_text(json.dumps(schema,indent=2))
    return m
