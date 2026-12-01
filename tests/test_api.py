from fastapi.testclient import TestClient

import aegis.api as api_module
from aegis.api import app

client = TestClient(app)


def test_home_and_health():
    assert client.get("/").status_code == 200
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] in {"ok", "degraded"}
    assert isinstance(response.json()["model_available"], bool)


def test_predict_rejects_out_of_range_sensor_value():
    payload = {
        "air_temperature_k": 900,
        "process_temperature_k": 310,
        "rotational_speed_rpm": 1500,
        "torque_nm": 40,
        "tool_wear_min": 120,
    }
    assert client.post("/predict", json=payload).status_code == 422


def test_predict_returns_503_without_model(monkeypatch):
    monkeypatch.setattr(api_module, "MODEL_PATH", type("MissingModel", (), {"is_file": lambda self: False})())
    payload = {
        "air_temperature_k": 300,
        "process_temperature_k": 310,
        "rotational_speed_rpm": 1500,
        "torque_nm": 40,
        "tool_wear_min": 120,
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 503
