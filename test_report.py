from ai.report_generator import ReportGenerator

report = ReportGenerator()

result = report.generate(
    student_id="23ucs014",
    honest_score=92.8,
    confidence=95.3,
    decision="GENUINE",
    similarity=93.6
)

print(result)