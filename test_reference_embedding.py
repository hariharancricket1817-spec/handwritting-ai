from ai.feature_extractor import FeatureExtractor

extractor = FeatureExtractor()

embedding, pages = extractor.extract_folder(
    "temp/processed/23ucs014"
)

print()

print("Embedding Shape")

print(embedding.shape)

print()

print("Pages Processed:", len(pages))

extractor.save_embedding(
    embedding,
    "embeddings/reference/23ucs014.pt"
)

print()

print("Saved Successfully")