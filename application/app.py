from datetime import datetime, timezone
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "project": "CloudSentry AI",
        "message": "Cloud Monitoring Platform",
        "status": "Running Successfully",
        "version": "1.0",
        "timestamp": datetime.now(timezone.utc).isoformat()
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "cloudsentry-api"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)