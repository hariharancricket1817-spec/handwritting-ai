from database.verification_db import save_report
from ai.pipeline import HandwritingPipeline

pipeline = HandwritingPipeline()

report = pipeline.verify(

    student_id="23ucs014",

    reference_pdf="uploads/reference/23ucs014/resume.pdf",

    assignment_pdf="uploads/reference/23ucs014/resume.pdf"

)

report_id = save_report(report)

print("Saved Report ID :", report_id)