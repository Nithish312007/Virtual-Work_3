
from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("coffee.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS coffee (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            votes INTEGER DEFAULT 0
        )
    """)

    count = conn.execute("SELECT COUNT(*) FROM coffee").fetchone()[0]

    if count == 0:
        conn.executemany(
            "INSERT INTO coffee (name, description) VALUES (?, ?)",
            [
                ("Cappuccino", "Rich espresso with steamed milk foam"),
                ("Latte", "Smooth coffee with creamy milk"),
                ("Espresso", "Strong and bold classic coffee"),
                ("Mocha", "Delicious chocolate coffee blend"),
                ("Americano", "Classic espresso with hot water"),
                ("Cold Coffee", "Refreshing chilled coffee")
            ]
        )

    conn.commit()
    conn.close()

@app.route("/")
def home():
    conn = get_db()
    coffees = conn.execute("SELECT * FROM coffee").fetchall()
    conn.close()
    return render_template("index.html", coffees=coffees)

@app.route("/vote/<int:coffee_id>", methods=["POST"])
def vote(coffee_id):
    conn = get_db()
    conn.execute(
        "UPDATE coffee SET votes = votes + 1 WHERE id = ?",
        (coffee_id,)
    )
    conn.commit()
    conn.close()
    return redirect(url_for("home"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
