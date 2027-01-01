import sys
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest
from sklearn.model_selection import train_test_split

from dataforge_ml.data import ADAPTERS, SEED, SPECS, DatasetAdapter, fetch_and_split, prepare


@pytest.fixture
def maintenance_raw():
    return pd.DataFrame({
        'UID': range(20),
        'Type': ['L', 'H'] * 10,
        'Torque [Nm]': range(20),
        'Machine failure': [0, 1] * 10,
        'TWF': [0] * 20,
    })


def test_maintenance_adapter_contract_and_offline_split(maintenance_raw, tmp_path, monkeypatch):
    adapter: DatasetAdapter = ADAPTERS['maintenance']
    assert adapter.source == SPECS['maintenance']['source']
    assert adapter.target == SPECS['maintenance']['target']

    X, y, groups = adapter.clean(maintenance_raw)
    assert list(X) == ['type', 'torque_nm']
    assert y.tolist() == [0, 1] * 10
    assert groups is None
    expected_train, expected_test = train_test_split(
        np.arange(len(X)), test_size=.2, stratify=y, random_state=SEED,
    )
    train, test = adapter.split(X, y, groups)
    np.testing.assert_array_equal(train, expected_train)
    np.testing.assert_array_equal(test, expected_test)

    legacy_X, legacy_y, _ = prepare('maintenance', maintenance_raw)
    pd.testing.assert_frame_equal(X, legacy_X)
    pd.testing.assert_series_equal(y, legacy_y)

    fake_repo = SimpleNamespace(data=SimpleNamespace(original=maintenance_raw))
    monkeypatch.setitem(
        sys.modules, 'ucimlrepo',
        SimpleNamespace(fetch_ucirepo=lambda id: fake_repo),
    )
    fetch_and_split('maintenance', tmp_path)
    train_data = pd.read_pickle(tmp_path / 'maintenance' / 'train.pkl')
    test_data = pd.read_pickle(tmp_path / 'maintenance' / 'test.pkl')
    pd.testing.assert_frame_equal(train_data['X'], X.iloc[expected_train].reset_index(drop=True))
    pd.testing.assert_frame_equal(test_data['X'], X.iloc[expected_test].reset_index(drop=True))
