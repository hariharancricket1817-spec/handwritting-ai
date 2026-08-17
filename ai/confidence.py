import numpy as np


class ConfidenceCalculator:

    def calculate(self, best_matches):

        scores = [
            item["similarity"]
            for item in best_matches
        ]

        average = np.mean(scores)

        minimum = np.min(scores)

        variance = np.var(scores)

        confidence = average * (1 - variance)

        return {

            "average_similarity": float(average),

            "minimum_similarity": float(minimum),

            "variance": float(variance),

            "confidence": float(confidence)

        }