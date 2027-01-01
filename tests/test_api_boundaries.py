"""Offline API boundary tests; mock inference, no real models or network."""
import json
import logging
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


def test_request_metrics_only_include_safe_fields(client, caplog):
    caplog.set_level(logging.INFO, logger='uvicorn.error.dataforge')
    headers = {'authorization': 'Bearer synthetic-header'}
    features = {'torque': 918273, 'type': 'synthetic-input'}
    assert client.post('/models/maintenance/predict?debug=synthetic-query',
                       headers=headers, json={'features': features}).status_code == 200
    assert client.get('/models/synthetic-key/schema').status_code == 404
    assert client.get('/synthetic-unknown').status_code == 404
    assert client.post('/phishing/predict-url', json={'url': {'private': 'synthetic-url'}}).status_code == 422
    assert client.post('/synthetic-path', content=b'x' * 262145).status_code == 413

    messages = [r.getMessage() for r in caplog.records if r.name == 'uvicorn.error.dataforge']
    assert 'synthetic' not in ''.join(messages)
    assert '918273' not in ''.join(messages)
    metrics = [json.loads(message) for message in messages]
    assert [(m['method'], m['route'], m['status']) for m in metrics] == [
        ('POST', '/models/{key}/predict', 200),
        ('GET', '/models/{key}/schema', 404),
        ('GET', 'unmatched', 404),
        ('POST', '/phishing/predict-url', 422),
        ('POST', 'unmatched', 413),
    ]
    for metric in metrics:
        assert set(metric) == {'method', 'route', 'status', 'duration_ms'}
        assert metric['duration_ms'] >= 0


def test_request_metrics_exclude_exception_details(monkeypatch, caplog):
    def fail(key):
        raise RuntimeError('synthetic-error')

    monkeypatch.setattr(api, 'load', fail)
    caplog.set_level(logging.INFO, logger='uvicorn.error.dataforge')
    with pytest.raises(RuntimeError, match='synthetic-error'):
        TestClient(api.app).get('/models/synthetic-key/schema')
    record, = [r for r in caplog.records if r.name == 'uvicorn.error.dataforge']
    assert json.loads(record.getMessage())['status'] == 500
    assert 'synthetic' not in record.getMessage()
    assert record.exc_info is None
