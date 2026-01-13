from flask import Flask, request, redirect
import sqlite3

app = Flask(__name__)

# Create database & table
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT,
            age INTEGER,
            country TEXT,
            mission TEXT,
            registered TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET"])
def home():
    return open("index.html").read()

@app.route("/submit", methods=["POST"])
def submit():
    data = request.form
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""
        INSERT INTO members (fullname, age, country, mission, registered)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["fullname"],
        data["age"],
        data["country"],
        data["mission"],
        data["registered"]
    ))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/admin")
def admin():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    rows = c.execute("SELECT * FROM members").fetchall()
    conn.close()

    html = "<h1>Saved Records</h1>"
    for r in rows:
        html += f"""
        <p>
        <b>ID:</b> {r[0]}<br>
        <b>Name:</b> {r[1]}<br>
        <b>Age:</b> {r[2]}<br>
        <b>Country:</b> {r[3]}<br>
        <b>Mission:</b> {r[4]}<br>
        <b>Registered:</b> {r[5]}
        </p><hr>
        """
    return html

if __name__ == "__main__":
    app.run()
