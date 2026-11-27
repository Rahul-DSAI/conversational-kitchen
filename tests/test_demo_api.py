from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["mode"] == "demo"

def test_list_recipes():
    response = client.get("/recipes")
    assert response.status_code == 200
    assert len(response.json()["items"]) >= 1

def test_mock_chat():
    response = client.post("/chat", json={"user_id": "demo-user", "message": "Suggest dinner"})
    assert response.status_code == 200
    assert response.json()["mode"] == "mock"
