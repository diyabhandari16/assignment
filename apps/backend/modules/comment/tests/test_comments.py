import json
from src.apps.backend.server import db
from src.apps.backend.modules.comment.comment_model import Comment


def test_create_and_list_comments(client):
    res = client.post("/api/tasks/1/comments",
                      json={"content": "Hello", "author": "Diya"})
    assert res.status_code == 201
    data = res.get_json()
    assert data["content"] == "Hello"

    res2 = client.get("/api/tasks/1/comments")
    assert res2.status_code == 200
    comments = res2.get_json()
    assert len(comments) >= 1


def test_update_comment(client):
    res = client.post("/api/tasks/2/comments",
                      json={"content": "Old text"})
    cid = res.get_json()["id"]
    res2 = client.put(f"/api/comments/{cid}",
                      json={"content": "Updated"})
    assert res2.status_code == 200
    assert res2.get_json()["content"] == "Updated"


def test_delete_comment(client):
    res = client.post("/api/tasks/3/comments",
                      json={"content": "To delete"})
    cid = res.get_json()["id"]
    res2 = client.delete(f"/api/comments/{cid}")
    assert res2.status_code == 200
    assert res2.get_json()["message"] == "deleted"
