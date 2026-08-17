from ai.handwriting_compare import HandwritingComparator

comparator = HandwritingComparator()

score = comparator.compare(
    "embeddings/reference/23ucs014.pt",
    "embeddings/reference/23ucs014.pt"
)

print("\nSimilarity Score\n")

print(score)