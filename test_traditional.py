from ai.traditional_features import TraditionalFeatureExtractor

extractor = TraditionalFeatureExtractor()

features = extractor.extract(
    "temp/processed/23ucs014/page_1.png"
)

print("\nTraditional Features\n")

for key, value in features.items():
    print(f"{key}: {value}")