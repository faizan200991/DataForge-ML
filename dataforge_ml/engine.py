import time
import json
from pathlib import Path
import numpy as np
import pandas as pd
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier, HistGradientBoostingClassifier
from sklearn.model_selection import StratifiedKFold, StratifiedGroupKFold, GridSearchCV
from sklearn.metrics import accuracy_score, balanced_accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, average_precision_score, confusion_matrix, brier_score_loss
from .data import SEED

def candidates():
    return {
      'dummy': (DummyClassifier(strategy='prior'), {}),
      'logistic': (LogisticRegression(max_iter=1000, class_weight='balanced', random_state=SEED), {'model__C':[0.1,1]}),
      'decision_tree': (DecisionTreeClassifier(class_weight='balanced',random_state=SEED), {'model__max_depth':[6,12]}),
      'random_forest': (RandomForestClassifier(n_estimators=100,class_weight='balanced',n_jobs=1,random_state=SEED), {'model__max_depth':[12,None]}),
      'extra_trees': (ExtraTreesClassifier(n_estimators=100,class_weight='balanced',n_jobs=1,random_state=SEED), {'model__max_depth':[12,None]}),
      'hist_gradient': (HistGradientBoostingClassifier(random_state=SEED,class_weight='balanced',max_iter=100), {'model__max_leaf_nodes':[15,31]})}

def make_pipeline(X, estimator):
    num=list(X.select_dtypes(include='number').columns); cat=[c for c in X if c not in num]
    prep=ColumnTransformer([('num',Pipeline([('impute',SimpleImputer(strategy='median',keep_empty_features=True)),('scale',StandardScaler())]),num),('cat',Pipeline([('impute',SimpleImputer(strategy='most_frequent',keep_empty_features=True)),('encode',OneHotEncoder(handle_unknown='ignore',sparse_output=False))]),cat)],remainder='drop')
    return Pipeline([('prep',prep),('model',estimator)])

def train_one(data_dir, out_dir, folds=3, tune=True, jobs=2):
    data_dir=Path(data_dir); out_dir=Path(out_dir); out_dir.mkdir(parents=True,exist_ok=True)
    d=pd.read_pickle(data_dir/'train.pkl'); X,y,g=d['X'],d['y'],d['groups']
    cv=StratifiedGroupKFold(folds,shuffle=True,random_state=SEED) if g is not None else StratifiedKFold(folds,shuffle=True,random_state=SEED)
    splits=list(cv.split(X,y,g)); assert all(y.iloc[a].nunique()==2 and y.iloc[b].nunique()==2 for a,b in splits), 'Each CV fold must contain both classes'
    rows=[]; best=None; best_score=-1
    for name,(est,grid) in candidates().items():
        start=time.perf_counter()
        search=GridSearchCV(make_pipeline(X,est),grid if tune else {},scoring={'ap':'average_precision','roc':'roc_auc','f1':'f1','balanced_accuracy':'balanced_accuracy','accuracy':'accuracy'},refit='ap',cv=splits,n_jobs=jobs,error_score='raise')
        search.fit(X,y)
        i=search.best_index_; r={'model':name,'cv_average_precision':float(search.best_score_),'cv_ap_std':float(search.cv_results_['std_test_ap'][i]),'cv_roc_auc':float(search.cv_results_['mean_test_roc'][i]),'cv_f1':float(search.cv_results_['mean_test_f1'][i]),'cv_balanced_accuracy':float(search.cv_results_['mean_test_balanced_accuracy'][i]),'cv_accuracy':float(search.cv_results_['mean_test_accuracy'][i]),'seconds':round(time.perf_counter()-start,2),'params':json.dumps(search.best_params_)}
        rows.append(r); print(data_dir.name,name,round(r['cv_average_precision'],4),flush=True)
        if name!='dummy' and r['cv_average_precision']>best_score:
            best_score=r['cv_average_precision']; best=(name,search.best_estimator_)
    board=pd.DataFrame(rows).sort_values('cv_average_precision',ascending=False); board.to_csv(out_dir/'leaderboard.csv',index=False)
    joblib.dump(best[1],out_dir/'pipeline.joblib',compress=3)
    (out_dir/'selection.json').write_text(json.dumps({'selected_model':best[0],'criterion':'training CV average precision (non-dummy models)','cv_average_precision':best_score,'folds':folds,'tuned':tune,'dummy_cv_average_precision':float(board.loc[board.model=='dummy','cv_average_precision'].iloc[0])},indent=2))
    return board

def score(y,p,threshold=.5):
    pred=(p>=threshold).astype(int)
    return {'accuracy':accuracy_score(y,pred),'balanced_accuracy':balanced_accuracy_score(y,pred),'precision':precision_score(y,pred,zero_division=0),'recall':recall_score(y,pred,zero_division=0),'f1':f1_score(y,pred,zero_division=0),'roc_auc':roc_auc_score(y,p),'average_precision':average_precision_score(y,p),'brier_score':brier_score_loss(y,p),'threshold':threshold,'confusion_matrix':confusion_matrix(y,pred,labels=[0,1]).tolist()}
