import os

from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename

from config import REFERENCE_FOLDER, ALLOWED_EXTENSIONS
from database.db import students, reference_samples

upload_reference = Blueprint("upload_reference", __name__)


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@upload_reference.route("/upload_reference", methods=["POST"])
def upload():

    student_id = request.form.get("student_id")
    student_name = request.form.get("student_name")

    if not student_id:
        return jsonify({"error": "Student ID required"}), 400

    if "file" not in request.files:
        return jsonify({"error": "PDF required"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Only PDF allowed"}), 400

    student_folder = os.path.join(REFERENCE_FOLDER, student_id)

    os.makedirs(student_folder, exist_ok=True)

    filename = secure_filename(file.filename)

    filepath = os.path.join(student_folder, filename)

    file.save(filepath)

    if students.find_one({"student_id": student_id}) is None:

        students.insert_one(
            {
                "student_id": student_id,
                "student_name": student_name
            }
        )

    reference_samples.insert_one(
        {
            "student_id": student_id,
            "pdf_path": filepath
        }
    )

    return jsonify(
        {
            "status": "success",
            "student": student_id,
            "pdf": filename
        }
    )
