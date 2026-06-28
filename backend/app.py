from pathlib import Path

from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib

# -----------------------------
# Initialize Flask App
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)
CORS(app)

# -----------------------------
# Load Model and Scaler
# -----------------------------

model = joblib.load(BASE_DIR / "model.pkl")
scaler = joblib.load(BASE_DIR / "scaler.pkl")

# -----------------------------
# Customer Segment Labels
# -----------------------------

segment_labels = {

    0: {
        "title": "Budget Customer",
        "description": "Low Income • Low Spending"
    },

    1: {
        "title": "Potential Customer",
        "description": "Moderate Income • High Spending"
    },

    2: {
        "title": "Premium Customer",
        "description": "High Income • High Spending"
    },

    3: {
        "title": "Careful Customer",
        "description": "High Income • Low Spending"
    },

    4: {
        "title": "Target Customer",
        "description": "Average Income • Average Spending"
    }

}

# -----------------------------
# Home Route
# -----------------------------

@app.route("/")
def home():
    return "Customer Segmentation API is Running!"

# -----------------------------
# Prediction Route
# -----------------------------

@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json()

        age = float(data["age"])

        income_inr = float(data["income"])

        spending_inr = float(data["spending"])

        # -----------------------------
        # Convert Income INR → USD → k$
        # -----------------------------

        INR_TO_USD = 1 / 86

        income_usd = income_inr * INR_TO_USD

        income = income_usd / 1000

        # -----------------------------
        # Estimate Spending Score
        # -----------------------------

        if income_inr <= 0:

            return jsonify({
                "error": "Annual income must be greater than zero."
            }), 400

        spending_score = (spending_inr / income_inr) * 100

        spending_score = max(1, min(100, spending_score))

        # -----------------------------
        # Scale Data
        # -----------------------------

        scaled_data = scaler.transform([[

            age,

            income,

            spending_score

        ]])

        cluster = int(model.predict(scaled_data)[0])

        result = segment_labels[cluster]

        return jsonify({

            "cluster": cluster,

            "segment": result["title"],

            "description": result["description"],

            "estimated_spending_score": round(spending_score, 1)

        })

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 400
# -----------------------------
# Run Flask Server
# -----------------------------

if __name__ == "__main__":
    app.run(debug=True)