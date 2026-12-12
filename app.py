
from flask import Flask, render_template, request
import pandas as pd
import joblib
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Load trained model
model = joblib.load("models/best_model.pkl")

# Create database
def init_db():
    conn = sqlite3.connect("database/predictions.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            locality TEXT,
            area REAL,
            bhk INTEGER,
            baths INTEGER,
            predicted_price REAL,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            city = request.form["city"]
            locality = request.form["locality"].strip()
            area = float(request.form["area"])
            bhk = int(request.form["bhk"])
            baths = int(request.form["baths"])

            if not locality or area <= 0 or bhk <= 0 or baths <= 0:
                raise ValueError()

            input_data = pd.DataFrame([{
                "City": city,
                "Locality": locality,
                "Total_Area": area,
                "BHK": bhk,
                "Baths": baths
            }])

            prediction = float(model.predict(input_data)[0])
            prediction = max(0, prediction)

            conn = sqlite3.connect("database/predictions.db")

            conn.execute("""
                INSERT INTO predictions
                (city, locality, area, bhk, baths,
                 predicted_price, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                city, locality, area, bhk, baths,
                prediction, datetime.now().isoformat()
            ))

            conn.commit()
            conn.close()

        except (ValueError, KeyError):
            error = "Please enter valid property details."

    return render_template(
        "index.html",
        prediction=prediction,
        error=error
    )


@app.route("/history")
def history():
    conn = sqlite3.connect("database/predictions.db")
    conn.row_factory = sqlite3.Row

    records = conn.execute(
        "SELECT * FROM predictions ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template("history.html", records=records)


@app.route("/dashboard")
def dashboard():
    conn = sqlite3.connect("database/predictions.db")
    conn.row_factory = sqlite3.Row

    stats = conn.execute("""
        SELECT
            COUNT(*) AS total,
            AVG(predicted_price) AS average,
            MAX(predicted_price) AS highest
        FROM predictions
    """).fetchone()

    recent = conn.execute("""
        SELECT city, locality, predicted_price, created_at
        FROM predictions
        ORDER BY id DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        stats=stats,
        recent=recent
    )
if __name__ == "__main__":
    app.run(debug=True)
