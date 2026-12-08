from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_healthz():
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_readyz_without_model():
    response = client.get("/readyz")
    assert response.status_code == 200
    assert "bedrock_model_configured" in response.json()
