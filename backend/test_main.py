from fastapi.testclient import TestClient
from main import app


def test_health():
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["model_loaded"] is True


def test_suburbs():
    with TestClient(app) as client:
        response = client.get("/suburbs")
        assert response.status_code == 200
        assert "Abbotsford" in response.json()["suburbs"]


def test_predict():
    with TestClient(app) as client:
        data = {
            "suburb": "Abbotsford",
            "type": "House",
            "rooms": 3,
            "bathroom": 2,
            "car": 1,
            "landsize": 150,
            "building_area": 120,
            "year_built": 1990,
        }
        response = client.post("/predict", json=data)
        assert response.status_code == 200
        assert response.json()["predicted_price"] > 0


def test_predict_without_optional_fields():
    with TestClient(app) as client:
        data = {
            "suburb": "Abbotsford",
            "type": "Unit",
            "rooms": 2,
            "bathroom": 1,
            "car": 1,
            "landsize": 0,
        }
        response = client.post("/predict", json=data)
        assert response.status_code == 200
        assert response.json()["predicted_price"] > 0


def test_unknown_suburb():
    with TestClient(app) as client:
        data = {
            "suburb": "Nowhere",
            "type": "House",
            "rooms": 3,
            "bathroom": 2,
            "car": 1,
            "landsize": 150,
        }
        response = client.post("/predict", json=data)
        assert response.status_code == 400
