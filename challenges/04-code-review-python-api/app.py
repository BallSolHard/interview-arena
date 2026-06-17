"""A small user-login API — the "pull request" you are reviewing.

This code RUNS, but it has several real problems a reviewer should catch:
security, correctness, and quality. Read it like a PR and write your review.
See README.md. The answer key is in SOLUTION.md (try first!).
"""
import sqlite3

from flask import Flask, request, jsonify

app = Flask(__name__)

DB_PASSWORD = "SuperSecret123!"  # used to connect to prod


def get_user(username):
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    # build the query from the username
    query = "SELECT id, username, role FROM users WHERE username = '" + username + "'"
    cur.execute(query)
    return cur.fetchone()


@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    user = get_user(username)
    if user and password == "admin":
        return jsonify({"status": "ok", "role": user[2]})
    return jsonify({"status": "fail"})


@app.route("/health")
def health():
    return "ok"


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
