import os
from flask import Flask, render_template, jsonify
from datetime import datetime, timezone

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
        "index.html",
        app_version=os.getenv("APP_VERSION", "1.0"),
        environment=os.getenv("ENVIRONMENT", "Production"),
        git_commit=os.getenv("GIT_COMMIT", "Local Development"),
        deployed_at=os.getenv("DEPLOYED_AT", "Not deployed yet")
    )

@app.route("/health")
def health():
    return jsonify({
        "status": "UP",
        "application": "Premium Parking",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
