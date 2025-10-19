import os
os.environ["HEALTHSEARCH_API_KEY"] = "test-key"
os.environ["EMBEDDING_BACKEND"] = "mock"

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_flow():
    # Unauthorized
    r = client.post("/add_note", json={"patient_id":"P1","note":"chest pain"})
    assert r.status_code == 401

    # Add a note
    r = client.post("/add_note",
                    headers={"X-API-Key":"test-key"},
                    json={"patient_id":"P1","note":"chest pain and shortness of breath"})
    assert r.status_code == 201

    # Search
    r = client.get("/search_notes", headers={"X-API-Key":"test-key"}, params={"q":"dyspnea"})
    assert r.status_code == 200
    data = r.json()
    assert "results" in data
    assert len(data["results"]) >= 1
