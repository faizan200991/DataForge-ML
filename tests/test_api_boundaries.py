"""Offline API boundary tests; mock inference, no real models or network."""
import json
import hashlib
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


class CompatibleModel:
    classes_ = np.array([0, 1])
    feature_names_in_ = np.array(['torque', 'type'])


@pytest.fixture
def artifact_client(monkeypatch, tmp_path):
    api.load.cache_clear()
    monkeypatch.setattr(api, 'ROOT', tmp_path)
    monkeypatch.setattr(api, 'SPECS', {'maintenance': {}})
    model_dir = tmp_path / 'maintenance'
    model_dir.mkdir()
    pipeline = b'synthetic pipeline placeholder'
    schema = b'{"torque":{"kind":"number"},"type":{"kind":"category"}}'
    (model_dir / 'pipeline.joblib').write_bytes(pipeline)
    (model_dir / 'schema.json').write_bytes(schema)
    manifest = {
        'files': {
            'maintenance/pipeline.joblib': hashlib.sha256(pipeline).hexdigest(),
            'maintenance/schema.json': hashlib.sha256(schema).hexdigest(),
        },
        'classes': {'maintenance': [0, 1]},
    }
    (tmp_path / 'manifest.json').write_text(json.dumps(manifest))
    monkeypatch.setattr(api.joblib, 'load', lambda path: CompatibleModel())
    yield TestClient(api.app)
    api.load.cache_clear()


def test_ready_validates_trusted_artifacts_and_metadata(artifact_client):
    response = artifact_client.get('/ready')
    assert response.status_code == 200
    assert response.json() == {'status': 'ready', 'models': 1}


@pytest.mark.parametrize('missing_artifact', ['pipeline.joblib', 'schema.json'])
def test_missing_artifact_returns_503(artifact_client, tmp_path, missing_artifact):
    (tmp_path / 'maintenance' / missing_artifact).unlink()
    response = artifact_client.get('/ready')
    assert response.status_code == 503
    assert artifact_client.get('/models/maintenance/schema').status_code == 503


def test_ready_returns_503_for_corrupt_artifact(artifact_client, tmp_path, monkeypatch):
    (tmp_path / 'maintenance' / 'pipeline.joblib').write_bytes(b'corrupt')
    monkeypatch.setattr(api.joblib, 'load', lambda path: pytest.fail('untrusted artifact was loaded'))
    response = artifact_client.get('/ready')
    assert response.status_code == 503


@pytest.mark.parametrize('model', [
    type('WrongClassOrderModel', (), {
        'classes_': np.array([1, 0]),
        'feature_names_in_': np.array(['torque', 'type']),
    })(),
    type('WrongSchemaModel', (), {
        'classes_': np.array([0, 1]),
        'feature_names_in_': np.array(['type', 'torque']),
    })(),
])
def test_ready_returns_503_for_incompatible_metadata(artifact_client, monkeypatch, model):
    api.load.cache_clear()
    monkeypatch.setattr(api.joblib, 'load', lambda path: model)
    response = artifact_client.get('/ready')
    assert response.status_code == 503
