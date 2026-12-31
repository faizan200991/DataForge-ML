import pandas as pd
import numpy as np
from dataforge_ml.data import prepare, url_features
from dataforge_ml.engine import make_pipeline, score
from sklearn.linear_model import LogisticRegression

def test_maintenance_leakage():
    d=pd.DataFrame({'UID':[1,2,3,4],'Product ID':['a','b','c','d'],'Type':['L','H','L','H'],'Torque [Nm]':[1,2,3,4],'Machine failure':[0,1,0,1],'TWF':[0,1,0,1],'HDF':[0,0,0,0],'PWF':[0,0,0,0],'OSF':[0,0,0,0],'RNF':[0,0,0,0]})
    X,y,_=prepare('maintenance',d); assert list(X)==['type','torque_nm']; assert y.tolist()==[0,1,0,1]

def test_url_no_network():
    f,g=url_features('https://a.example.com/path?q=1'); assert g=='example.com'; assert f['https']==1

def test_phishing_label_and_domain():
    X,y,g=prepare('phishing',pd.DataFrame({'URL':['https://example.com','https://x.example.org'],'Label':[1,0]})); assert y.tolist()==[0,1]; assert g.tolist()==['example.com','example.org']

def test_shoppers_leakage():
    X,y,_=prepare('shoppers',pd.DataFrame({'Revenue':[False,True],'PageValues':[0,100],'Month':['May','June'],'Browser':[1,2]})); assert 'pagevalues' not in X; assert X.browser.tolist()==['1','2']

def test_credit_leakage():
    X,y,_=prepare('credit',pd.DataFrame({'ID':[1,2],'X2':[1,2],'AGE':[40,30],'X1':[100,200],'Y':[0,1]})); assert list(X)==['x1']

def test_pipeline_unknown_category():
    X=pd.DataFrame({'number':[0.,1.,2.,3.],'category':['a','b','a','b']}); y=[0,0,1,1]; p=make_pipeline(X,LogisticRegression()).fit(X,y); assert p.predict_proba(pd.DataFrame({'number':[np.nan],'category':['new']})).shape==(1,2)

def test_metrics():
    m=score([0,1],np.array([.1,.9])); assert m['accuracy']==1 and m['confusion_matrix']==[[1,0],[0,1]]
