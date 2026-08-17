import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
REFERENCE_FOLDER = os.path.join(UPLOAD_FOLDER, "reference")
ASSIGNMENT_FOLDER = os.path.join(UPLOAD_FOLDER, "assignments")
TEMP_FOLDER = os.path.join(BASE_DIR, "temp")

ALLOWED_EXTENSIONS = {"pdf"}
MAX_CONTENT_LENGTH = 25 * 1024 * 1024

MONGO_URI = "mongodb://localhost:27017"
DATABASE_NAME = "handwriting_verification"