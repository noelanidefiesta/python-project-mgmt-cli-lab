from storage.json_store import JsonStore
from models.user import User
from models.project import Project
from models.task import Task
import os, tempfile, json

def test_user_project_task_roundtrip(tmp_path):
    db_path = tmp_path / "db.json"
    store = JsonStore(str(db_path))

    data = {}
    data["users"] = []
    data["projects"] = []
    data["tasks"] = []

    u = User("Alex", "alex@example.com")
    p = Project("CLI Tool", u.email, "Build CLI", "2025-12-31")
    t = Task("Implement add-task", "pending", u.email)

    data["users"].append(u.to_dict())
    data["projects"].append(p.to_dict())
    data["tasks"].append({**t.to_dict(), "project_title": p.title})

    store.save(data)
    loaded = store.load()

    assert loaded["users"][0]["email"] == "alex@example.com"
    assert loaded["projects"][0]["owner_email"] == "alex@example.com"
    assert loaded["tasks"][0]["project_title"] == "CLI Tool"
