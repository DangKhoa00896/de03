import os
os.environ["SQLITE_PATH"] = "test.db"
from app import app

def test_home():
    assert app.test_client().get("/").status_code == 200

def test_users():
    data = app.test_client().get("/api/users").get_json()
    assert len(data) >= 3

def test_crud():
    c = app.test_client()
    c.post("/add", data={"name": "Test"})
    uid = c.get("/api/users").get_json()[-1]["id"]
    c.post("/edit/%d" % uid, data={"name": "Test2"})
    assert any(u["name"] == "Test2" for u in c.get("/api/users").get_json())
    c.get("/delete/%d" % uid)
    assert all(u["id"] != uid for u in c.get("/api/users").get_json())
