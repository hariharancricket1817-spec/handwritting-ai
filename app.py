import os

from flask import Flask
from flask_cors import CORS

from config import (
    REFERENCE_FOLDER,
    ASSIGNMENT_FOLDER,
    TEMP_FOLDER,
    MAX_CONTENT_LENGTH
)

# -------------------------------
# Import Routes
# -------------------------------

from routes.upload_reference import upload_reference
from routes.verify import verify_bp

# -------------------------------
# Create Flask App
# -------------------------------

app = Flask(__name__)

CORS(app)

app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

# -------------------------------
# Create Required Folders
# -------------------------------

os.makedirs(REFERENCE_FOLDER, exist_ok=True)
os.makedirs(ASSIGNMENT_FOLDER, exist_ok=True)
os.makedirs(TEMP_FOLDER, exist_ok=True)

# Optional folders used by AI
os.makedirs("processed", exist_ok=True)
os.makedirs("embeddings", exist_ok=True)

# -------------------------------
# Home Route
# -------------------------------

@app.route("/")
def home():

    return {
        "project": "AI Handwriting Verification",
        "version": "1.0",
        "database": "MongoDB",
        "ai_engine": "ResNet50 + Traditional Features",
        "status": "Running"
    }

# -------------------------------
# Register Routes
# -------------------------------

app.register_blueprint(upload_reference)
app.register_blueprint(verify_bp)

# -------------------------------
# Run Server
# -------------------------------

if __name__ == "__main__":

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5001
    )