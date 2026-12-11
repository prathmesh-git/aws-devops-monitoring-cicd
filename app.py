from flask import Flask, jsonify, render_template
import os
import socket
import platform
from datetime import datetime, timezone

app = Flask(__name__)
STARTED_AT = datetime.now(timezone.utc)

@app.get("/")
def home():
    return render_template(
        "index.html",
        hostname=socket.gethostname(),
        environment=os.getenv("APP_ENV", "development"),
        app_version=os.getenv("APP_VERSION", "1.0.0"),
        python_version=platform.python_version(),
        flask_version=__import__("flask").__version__,
        started_at=STARTED_AT.strftime("%Y-%m-%d %H:%M:%S UTC"),
    )

@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.get("/api/info")
def api_info():
    return jsonify({
        "message": "AWS DevOps Monitoring & CI/CD project is running",
        "hostname": socket.gethostname(),
        "environment": os.getenv("APP_ENV", "development"),
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
