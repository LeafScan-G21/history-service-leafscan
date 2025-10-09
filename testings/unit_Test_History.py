import sys
from pathlib import Path

# Add the project root directory to sys.path
sys.path.append(str(Path(__file__).resolve().parents[1]))

import pytest
from fastapi.testclient import TestClient
from main import app
import routes.history as routes_history
import database

class InsertOneResult:
    def __init__(self, inserted_id):
        self.inserted_id = inserted_id

class FakeCursor:
    def __init__(self, records):
        self._records = records

    def sort(self, *args, **kwargs):
        return self

    def __aiter__(self):
        async def gen():
            for r in self._records:
                yield r
        return gen()

class FakeCollection:
    def __init__(self):
        self._data = []
        self._next = 1

    async def insert_one(self, doc):
        _id = f"fakeid{self._next}"
        self._next += 1
        stored = doc.copy()
        stored["_id"] = _id
        self._data.append(stored)
        return InsertOneResult(_id)

    def find(self, query):
        user_id = query.get("user_id")
        matching = [d.copy() for d in self._data if d.get("user_id") == user_id]
        return FakeCursor(matching)

@pytest.fixture(autouse=True)
def patch_db(monkeypatch):
    fake = FakeCollection()
    monkeypatch.setattr(database, "history_collection", fake)
    monkeypatch.setattr(routes_history, "history_collection", fake)
    return fake

def test_post_and_get_history():
    client = TestClient(app)

    payload = {
        "user_id": "pc_test_user",
        "image_url": "http://example.com/leaf.jpg",
        "prediction": "diseased",
        "confidence": 0.9,
        "disease": "Powdery Mildew",
        "description": "Test from PC",
        "plant": "Rose",
        "treatment": "Remove infected leaves"
    }

    resp = client.post("/history/", json=payload)
    assert resp.status_code == 200, resp.text
    data = resp.json()
    assert data["user_id"] == payload["user_id"]
    assert data["image_url"] == payload["image_url"]
    assert "_id" in data
    assert "created_at" in data

    resp2 = client.get(f"/history/{payload['user_id']}")
    assert resp2.status_code == 200, resp2.text
    arr = resp2.json()
    assert isinstance(arr, list)
    assert any(item["_id"] == data["_id"] for item in arr)