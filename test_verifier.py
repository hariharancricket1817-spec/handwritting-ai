from ai.verifier import HandwritingVerifier
from ai.traditional_features import TraditionalFeatureExtractor

verifier = HandwritingVerifier()

feature = TraditionalFeatureExtractor()

reference_features = feature.extract(
    "temp/processed/23ucs014/page_1.png"
)

assignment_features = feature.extract(
    "temp/processed/23ucs014/page_1.png"
)

report = verifier.verify(
    student_id="23UCS014",
    reference_embedding_path="embeddings/reference/23ucs014.pt",
    assignment_embedding_path="embeddings/reference/23ucs014.pt",
    reference_features=reference_features,
    assignment_features=assignment_features
)

print()

print(report)