from flask import Flask, render_template, request, session, redirect
import sqlite3

app = Flask(__name__)
app.secret_key = "vulnlab-dev-secret-key"


def get_db():
    connection = sqlite3.connect("database.db")
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
def home():
    if "username" not in session:
        return redirect("/login")

    if session.get("role") != "admin":
        return redirect("/login")

    connection = get_db()
    users = connection.execute(
        "SELECT id,username,role FROM users;"
    ).fetchall()

    connection.close()

    return render_template("index.html", users=users)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        connection = get_db()
        user = connection.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        if user is None:
            connection.close()
            return redirect("/login")

        if user["password"] != password:
            connection.close()
            return redirect("/login")
        session["username"] = user["username"]
        session["role"] = user["role"]

        connection.close()

    return redirect("/dashboard")


@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect("/login")

    return render_template("dashboard.html", username=session["username"])


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

