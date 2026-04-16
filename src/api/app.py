import os
import sys
from pathlib import Path

from flask import Flask, request, jsonify

# Allow running this file directly: `python src/api/app.py`.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from model.intent_model import IntentModel

app = Flask(__name__)
model = IntentModel()


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    text = data.get("text")
    print(f"Received inventor details for prediction: {text}")
    return jsonify(model.predict(text))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=6000)
