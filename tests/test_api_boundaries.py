"""Offline API boundary tests; mock inference, no real models or network."""
import pytest
import numpy as np
from fastapi.testclient import TestClient
from dataforge_ml import api

class MockModel:
    def predict_proba(self, frame): return np.tile([.75,.25],(len(frame),1))
@pytest.fixture
def client(monkeypatch):
    def load(key):
        if key!='maintenance': raise api.HTTPException(404,'Model not installed')
        return MockModel(), {'torque':{'kind':'number'},'type':{'kind':'category'}}
    monkeypatch.setattr(api,'load',load)
    return TestClient(api.app)
def test_good_request(client):
    r=client.post('/models/maintenance/predict',json={'features':{'torque':40,'type':'L'}}); assert r.status_code==200 and r.json()['prediction']==0
@pytest.mark.parametrize('features',[{'torque':40},{'torque':40,'type':'L','extra':1},{'torque':'bad','type':'L'},{'torque':40,'type':2}])
def test_bad_features(client,features):
    assert client.post('/models/maintenance/predict',json={'features':features}).status_code==422
@pytest.mark.parametrize('rows',[[],[{'features':{'torque':40,'type':'L'}}]*101])
def test_batch_limit(client,rows):
    assert client.post('/models/maintenance/predict/batch',json={'rows':rows}).status_code==422
def test_body_limit(client):
    assert client.post('/models/maintenance/predict',content=b'x'*262145).status_code==413
def test_unknown_model(client):
    assert client.post('/models/not-installed/predict',json={'features':{}}).status_code==404
def test_malformed_json(client):
    assert client.post('/models/maintenance/predict',content=b'{',headers={'content-type':'application/json'}).status_code==422
