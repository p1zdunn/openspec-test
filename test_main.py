from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_and_get_task():
    res = client.post("/tasks?title=Test")
    assert res.status_code == 200
    assert res.json()["title"] == "Test"

def test_delete_task():
    client.post("/tasks?title=ToDelete")
    res = client.delete("/tasks/1")
    assert res.status_code == 200

def test_task_tags_and_filter():
    res = client.post("/tasks?title=WorkTask&tags=Work,Urgent")
    assert res.status_code == 200
    assert res.json()["tags"] == ["work", "urgent"]
    
    filtered = client.get("/tasks?tag=work")
    assert len(filtered.json()) >= 1
