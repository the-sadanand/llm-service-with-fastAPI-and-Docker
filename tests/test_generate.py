import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from app.main import app

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_generate_no_key():
    response = client.post("/generate", json={"prompt": "Hello"})
    assert response.status_code in (401, 422)
