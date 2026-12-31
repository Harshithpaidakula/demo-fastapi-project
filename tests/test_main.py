
from fastapi.testclient import TestClient
from main import app  # Change to "from app.main import app" if inside app/ folder

client = TestClient(app)

def test_read_docs():
    response = client.get("/docs")
    assert response.status_code == 200
