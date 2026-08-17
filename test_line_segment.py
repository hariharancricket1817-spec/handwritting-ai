from ai.line_segmenter import LineSegmenter

segmenter = LineSegmenter()

lines = segmenter.segment(
    "temp/processed/23ucs014/page_1.png",
    "temp/lines/23ucs014"
)

print()

print("Lines Found:", len(lines))

print()

for line in lines:
    print(line)