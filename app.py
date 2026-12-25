from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def get_db():

	connection = sqlite3.connect("database.db")
	connection.row_factory = sqlite3.Row

	return connection

@app.route("/")

def home():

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
			return "User not found"

		if user["password"] != password:
			connection.close()
			return "Incorrect password"

		connection.close()
		return "Login Successful!"

if __name__ == "__main__":
        app.run(host="127.0.0.1", port=5000, debug=True)


