from ai.text_detector import TextDetector

detector = TextDetector()

result = detector.detect(
    "processed/reference/23ucs014/page_1.png"
)

print(result)