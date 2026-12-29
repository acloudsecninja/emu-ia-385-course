"""IA 385 Lab 5/6 - deliberately vulnerable storefront.

VULN_MODE=true  -> string-concatenated SQL (injectable)
VULN_MODE=false -> parameterized queries (defended, Lab 6)
"""
import os
import time
import mysql.connector
from flask import Flask, request, render_template_string

app = Flask(__name__)
VULN = os.environ.get("VULN_MODE", "true").lower() == "true"

PAGE = """<!doctype html><title>Storefront</title><body>
<h1>Acme Storefront</h1>
<form method="get" action="/search">
  <input name="q" size="40" placeholder="search products">
  <button>Search</button>
</form>
<form method="post" action="/login">
  <input name="u" placeholder="username"><input name="p" type="password" placeholder="password">
  <button>Login</button>
</form>
<pre>{{ result }}</pre>
</body>"""


def db():
    for _ in range(30):
        try:
            return mysql.connector.connect(
                host=os.environ["DB_HOST"], user=os.environ["DB_USER"],
                password=os.environ["DB_PASS"], database=os.environ["DB_NAME"])
        except mysql.connector.Error:
            time.sleep(2)
    raise RuntimeError("database not reachable")


def run(query, params=None):
    conn = db()
    cur = conn.cursor()
    cur.execute(query, params or ())
    rows = cur.fetchall()
    cur.close(); conn.close()
    return rows


@app.route("/")
def index():
    return render_template_string(PAGE, result="")


@app.route("/search")
def search():
    q = request.args.get("q", "")
    try:
        if VULN:
            rows = run(f"SELECT name, price FROM products WHERE name LIKE '%{q}%'")
        else:
            rows = run("SELECT name, price FROM products WHERE name LIKE %s", (f"%{q}%",))
        out = "\n".join(f"{n} - ${p}" for n, p in rows) or "no results"
    except Exception as e:
        # Vulnerable mode leaks the raw DB error to the user (classic SQLi tell)
        out = f"ERROR: {e}" if VULN else "an error occurred"
    return render_template_string(PAGE, result=out)


@app.route("/login", methods=["POST"])
def login():
    u, p = request.form.get("u", ""), request.form.get("p", "")
    try:
        if VULN:
            rows = run(f"SELECT username FROM users WHERE username = '{u}' AND password = '{p}'")
        else:
            rows = run("SELECT username FROM users WHERE username = %s AND password = %s", (u, p))
        out = f"welcome {rows[0][0]}" if rows else "login failed"
    except Exception as e:
        out = f"ERROR: {e}" if VULN else "an error occurred"
    return render_template_string(PAGE, result=out)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
