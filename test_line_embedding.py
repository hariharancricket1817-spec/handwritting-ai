from ai.line_embedding import LineEmbeddingExtractor

extractor = LineEmbeddingExtractor()

result = extractor.process_folder(
    "temp/lines/23ucs014",
    "embeddings/reference/23ucs014/page_1"
)

print()

print("Generated", len(result), "line embeddings")

for item in result:

    print(item)