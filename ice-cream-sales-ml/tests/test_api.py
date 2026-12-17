from fastapi.testclient import TestClient

from ice_cream_ml import api


class ConstantModel:
    def predict(self, features):
        assert list(features.columns) == ["temperature_c"]
        return [100.5]


def test_predict_returns_model_estimate(monkeypatch):
    monkeypatch.setattr(api, "model", ConstantModel())
    client = TestClient(api.app)

    response = client.post("/predict", json={"temperature_c": 30})

    assert response.status_code == 200
    assert response.json() == {
        "temperature_c": 30.0,
        "predicted_sales": 100.5,
    }


def test_predict_rejects_temperature_outside_supported_range(monkeypatch):
    monkeypatch.setattr(api, "model", ConstantModel())
    client = TestClient(api.app)

    response = client.post("/predict", json={"temperature_c": 55})

    assert response.status_code == 422


def test_load_model_uses_registered_mlflow_uri(monkeypatch):
    expected_model = ConstantModel()
    monkeypatch.setenv(
        "MLFLOW_MODEL_URI", "models:/GelatoMagicoSalesRegressor@champion"
    )
    monkeypatch.setattr(api.mlflow.pyfunc, "load_model", lambda uri: expected_model)

    api.load_model()

    assert api.model is expected_model
