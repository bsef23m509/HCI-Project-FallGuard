"""
FallGuard - API Tests
Run with: pytest backend/tests/test_api.py -v
Requires: backend dependencies installed, model trained.
"""

import sys
import pytest
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2]))
sys.path.insert(0, str(Path(__file__).parents[2] / "fall_detection" / "src"))

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)
WINDOW_SIZE = 512


def make_window(seed: int = 0) -> list:
    rng = np.random.default_rng(seed)
    return rng.normal(-0.03, 0.10, WINDOW_SIZE).tolist()


# ------------------------------------------------------------------ #

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_model_info():
    r = client.get("/model/info")
    # 503 if model not yet trained — that's acceptable in test environment
    assert r.status_code in (200, 503)
    if r.status_code == 200:
        data = r.json()
        assert "model_name" in data
        assert "n_features" in data


def test_predict_valid():
    r = client.post("/predict", json={"sensor_window": make_window()})
    if r.status_code == 503:
        pytest.skip("Model not trained yet.")
    assert r.status_code == 200
    data = r.json()
    assert data["predicted_class"] in ("non_fall", "fall")
    assert 0.0 <= data["confidence"] <= 1.0
    assert "class_probabilities" in data


def test_predict_wrong_length():
    r = client.post("/predict", json={"sensor_window": [0.0] * 300})
    assert r.status_code == 422


def test_predict_empty():
    r = client.post("/predict", json={"sensor_window": []})
    assert r.status_code == 422


def test_incidents_list():
    r = client.get("/incidents")
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_active_incidents():
    r = client.get("/incidents/active")
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_incident_not_found():
    r = client.get("/incidents/999999")
    assert r.status_code == 404


def test_simulate_valid_index():
    r = client.post("/simulate", json={"window_index": 0})
    if r.status_code == 503:
        pytest.skip("Dataset or model not available.")
    assert r.status_code == 200
    data = r.json()
    assert "prediction" in data
    assert "window_index" in data


def test_simulate_invalid_index():
    r = client.post("/simulate", json={"window_index": 9999999})
    assert r.status_code in (422, 503)


def test_acknowledge_nonexistent():
    r = client.post("/incidents/999999/acknowledge",
                    json={"caregiver_note": "test"})
    assert r.status_code == 422
