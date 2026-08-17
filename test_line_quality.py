import os

from ai.line_quality import LineQuality

quality = LineQuality()

folder = "temp/lines/23ucs014"

print()

for file in sorted(os.listdir(folder)):

    if file.endswith(".png"):

        score = quality.score(
            os.path.join(folder, file)
        )

        print(file, "->", round(score, 3))