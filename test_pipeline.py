from ai.pipeline import HandwritingPipeline

pipeline = HandwritingPipeline()

result = pipeline.verify(
    student_id="23ucs014",
    assignment_pdf="uploads/assignment/23ucs014/hari_page2.pdf"
)

print(result)