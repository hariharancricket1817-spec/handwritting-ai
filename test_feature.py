from ai.feature_extractor import FeatureExtractor

extractor = FeatureExtractor()

image_path = "temp/processed/23ucs014/page_1.png"

embedding = extractor.extract(image_path)

print("\nEmbedding Shape:\n")

print(embedding.shape)

save_path = "embeddings/reference/23ucs014.pt"

extractor.save_embedding(embedding, save_path)

print("\nEmbedding Saved Successfully!\n")