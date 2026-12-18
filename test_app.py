import os
os.environ["SQLITE_PATH"] = "test.db"
from app import app

def test_home():
    assert app.test_client().get("/").status_code == 200

def test_users():
    data = app.test_client().get("/api/users").get_json()
    assert len(data) >= 3
