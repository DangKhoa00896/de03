import os, sqlite3
from flask import Flask, request, redirect, jsonify

app = Flask(__name__)
DB_HOST = os.environ.get("DB_HOST")
PH = "%s" if DB_HOST else "?"

def get_conn():
    if DB_HOST:
        import pymysql
        return pymysql.connect(host=DB_HOST, user=os.environ.get("DB_USER"),
            password=os.environ.get("DB_PASSWORD"), database=os.environ.get("DB_NAME"), charset="utf8mb4")
    return sqlite3.connect(os.environ.get("SQLITE_PATH", "users.db"))

def init_db():
    conn = get_conn(); cur = conn.cursor()
    if DB_HOST:
        cur.execute("CREATE TABLE IF NOT EXISTS user (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL)")
    else:
        cur.execute("CREATE TABLE IF NOT EXISTS user (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL)")
    cur.execute("SELECT COUNT(*) FROM user")
    if cur.fetchone()[0] == 0:
        for n in ["Truong Hoang Dang Khoa", "Nguyen Van An", "Tran Thi Binh"]:
            cur.execute("INSERT INTO user (name) VALUES (" + PH + ")", (n,))
    conn.commit(); conn.close()

def get_users():
    init_db()
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT id, name FROM user ORDER BY id")
    rows = cur.fetchall(); conn.close()
    return [{"id": r[0], "name": r[1]} for r in rows]

@app.route("/")
def index():
    db = "MySQL" if DB_HOST else "SQLite"
    items = "".join("<tr><td>%s</td><td>%s</td><td><a href='/edit/%s'>Sua</a> | <a href='/delete/%s'>Xoa</a></td></tr>" % (u["id"], u["name"], u["id"], u["id"]) for u in get_users())
    return ("<html><head><meta charset='UTF-8'><title>de03</title></head>"
            "<body style='font-family:sans-serif;max-width:600px;margin:40px auto'>"
            "<h1>de03 - Quan ly User</h1><p>DH52300896 - Truong Hoang Dang Khoa | Ca 2 | DB: " + db + "</p>"
            "<table border='1' cellpadding='6'><tr><th>ID</th><th>Name</th><th>Thao tac</th></tr>" + items + "</table><p><a href='/add'>+ Them user</a></p>"
            "</body></html>")

@app.route("/api/users")
def api_users():
    return jsonify(get_users())

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/add", methods=["GET", "POST"])
def add_user():
    if request.method == "POST" and request.form.get("name"):
        init_db()
        conn = get_conn(); cur = conn.cursor()
        cur.execute("INSERT INTO user (name) VALUES (" + PH + ")", (request.form["name"],))
        conn.commit(); conn.close()
        return redirect("/")
    return ("<html><head><meta charset='UTF-8'></head><body style='font-family:sans-serif;margin:40px'>"
            "<h2>Them user</h2><form method='post'><input name='name' required> "
            "<button type='submit'>Them</button></form><a href='/'>Quay lai</a></body></html>")

@app.route("/delete/<int:uid>")
def delete_user(uid):
    init_db()
    conn = get_conn(); cur = conn.cursor()
    cur.execute("DELETE FROM user WHERE id = " + PH, (uid,))
    conn.commit(); conn.close()
    return redirect("/")

@app.route("/edit/<int:uid>", methods=["GET", "POST"])
def edit_user(uid):
    from html import escape
    init_db()
    conn = get_conn(); cur = conn.cursor()
    if request.method == "POST" and request.form.get("name"):
        cur.execute("UPDATE user SET name = " + PH + " WHERE id = " + PH, (request.form["name"], uid))
        conn.commit(); conn.close()
        return redirect("/")
    cur.execute("SELECT name FROM user WHERE id = " + PH, (uid,))
    row = cur.fetchone(); conn.close()
    if not row:
        return redirect("/")
    return ("<html><head><meta charset='UTF-8'></head><body style='font-family:sans-serif;margin:40px'>"
            "<h2>Sua user #" + str(uid) + "</h2><form method='post'>"
            "<input name='name' required value='" + escape(row[0], quote=True) + "'> "
            "<button type='submit'>Luu</button></form><a href='/'>Quay lai</a></body></html>")
