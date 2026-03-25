import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from api import app

client = TestClient(app)


def test_valid_question():
    response = client.post(
        "/ask",
        json={"question": "What is production of Wheat in 2018?"}
    )

    assert response.status_code == 200
    assert "answer" in response.json()
