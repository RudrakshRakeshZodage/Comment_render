from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
import sys

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Load models
# Since we are deploying to Render, we expect the models to be in the same directory
# or handled via relative paths from where the app runs.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "clf.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")

clf = None
vectorizer = None

try:
    print(f"Loading models from: {BASE_DIR}")
    if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
        clf = joblib.load(MODEL_PATH)
        vectorizer = joblib.load(VECTORIZER_PATH)
        print("Models loaded successfully.")
    else:
        print("Error: Model files not found.")
        print(f"Checked: {MODEL_PATH} and {VECTORIZER_PATH}")
except Exception as e:
    print(f"Error loading models: {e}")

@app.route("/")
def home():
    status = "running"
    if clf is None or vectorizer is None:
        status = "running (models not loaded)"
    return jsonify({
        "message": f"AI Comment Classifier API is {status}.",
        "endpoints": {
            "/predict": "POST - {'text': 'your comment'}"
        }
    })

@app.route("/predict", methods=["POST"])
def predict():
    if clf is None or vectorizer is None:
        return jsonify({"error": "Models are not loaded on server."}), 500

    try:
        data = request.get_json()
        if not data or "text" not in data:
            return jsonify({"error": "No text provided"}), 400
        
        text = data.get("text", "").strip()
        if not text:
            return jsonify({"error": "Empty text"}), 400

        # Transform and predict
        X = vectorizer.transform([text])
        pred = clf.predict(X)[0]
        proba = max(clf.predict_proba(X)[0])

        label = "AI" if pred == 1 else "Human"
        
        return jsonify({
            "prediction": label,
            "confidence": round(proba * 100, 2),
            "is_ai": bool(pred == 1)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Local verification
    # Run with: python main.py
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
