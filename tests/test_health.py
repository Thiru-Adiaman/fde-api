from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    
def test_echo():
    response = client.get("/echo/firstMessage")
    assert response.status_code == 200
    assert response.json() == "How is Ishaan?"

def test_echo_default():
    response = client.get("/echo/hello")
    assert response.status_code == 200
    assert response.json() == "Hi, this is my first publicly deployed web service!"