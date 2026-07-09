import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, BASE_DIR)

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

from model.predict import predict_stress
from database.db import create_table, get_connection

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

CORS(app)


# ---------------- HOME ----------------

@app.route("/")
def splash():
    return render_template("splash.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/predict-page")
def predict_page():
    return render_template("predict.html")


# ---------------- PREDICTION ----------------

@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    if not data:
        return jsonify({"error": "No data received"}), 400

    message = data.get("message", "").strip()

    if message == "":
        return jsonify({"error": "Message is required"}), 400

    # Predict using ML model
    stress = predict_stress(message)

    # Demo values based on prediction
    if stress.lower() == "low":
        score = 25
        confidence = 97
        mood = "Relaxed"
        risk = "Low"
        summary = "Employee appears relaxed and is not showing significant signs of stress."

    elif stress.lower() == "medium":
        score = 60
        confidence = 93
        mood = "Slightly Stressed"
        risk = "Moderate"
        summary = "Employee is showing moderate stress. A workload review and short break are recommended."

    else:
        score = 90
        confidence = 95
        mood = "Highly Stressed"
        risk = "High"
        summary = "Employee is showing high stress. Immediate attention and wellness support are recommended."

    # Save prediction to database
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO predictions (employee_message, stress_level)
        VALUES (?, ?)
        """,
        (message, stress)
    )

    conn.commit()
    conn.close()

    # Return response to dashboard
    return jsonify({
        "stress_level": stress,
        "stress_score": score,
        "confidence": confidence,
        "mood": mood,
        "risk_level": risk,
        "summary": summary
    })
@app.route("/history")
def history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT employee_message,
            stress_level,
            created_at
        FROM predictions
        ORDER BY id DESC
        LIMIT 10
    """)

    rows = cursor.fetchall()
    conn.close()

    history = []

    for row in rows:
        history.append({
            "message": row["employee_message"],
            "stress": row["stress_level"],
            "time": row["created_at"]
        })

    return jsonify(history)


# ---------------- RUN APP ----------------

if __name__ == "__main__":
    create_table()
    app.run(debug=True)