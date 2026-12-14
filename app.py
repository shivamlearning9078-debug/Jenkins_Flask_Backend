
from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "AWS DevOps Deployment App",
        "service": "Flask Backend",
        "status": "Running",
        "message": "Welcome to the Flask API"
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "flask-backend"
    }), 200


@app.route("/api/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True) or {}

    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    message = data.get("message", "").strip()

    if not name or not email or not message:
        return jsonify({
            "success": False,
            "message": "All fields are required"
        }), 400

    return jsonify({
        "success": True,
        "message": "Form submitted successfully!",
        "submitted_data": {
            "name": name,
            "email": email,
            "message": message
        },
        "processed_by": "Flask Backend",
        "timestamp": datetime.now().isoformat()
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
