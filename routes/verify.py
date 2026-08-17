from flask import Blueprint, request, jsonify
import os

from ai.pipeline import HandwritingPipeline
from database.verification_db import save_report

verify_bp = Blueprint("verify", __name__)

pipeline = HandwritingPipeline()


@verify_bp.route("/verify", methods=["POST"])
def verify_handwriting():

    try:

        student_id = request.form["student_id"]

        reference_pdf = request.files["reference_pdf"]

        assignment_pdf = request.files["assignment_pdf"]

        # ------------------------------------
        # Save PDFs
        # ------------------------------------

        reference_folder = f"uploads/reference/{student_id}"
        assignment_folder = f"uploads/assignment/{student_id}"

        os.makedirs(reference_folder, exist_ok=True)
        os.makedirs(assignment_folder, exist_ok=True)

        reference_path = os.path.join(
            reference_folder,
            reference_pdf.filename
        )

        assignment_path = os.path.join(
            assignment_folder,
            assignment_pdf.filename
        )

        reference_pdf.save(reference_path)
        assignment_pdf.save(assignment_path)

        # ------------------------------------
        # Run AI
        # ------------------------------------

        report = pipeline.verify(

            student_id,

            reference_path,

            assignment_path

        )

        # ------------------------------------
        # Save MongoDB
        # ------------------------------------

        report_id = save_report(report)

        report["report_id"] = report_id

        return jsonify(report)

    except Exception as e:

        return jsonify({

            "status": "ERROR",

            "message": str(e)

        }), 500