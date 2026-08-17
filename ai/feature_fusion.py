class FeatureFusion:

    def calculate_score(
        self,
        deep_similarity,
        traditional_similarity
    ):

        honest_score = (
            deep_similarity * 0.75 +
            traditional_similarity * 0.25
        )

        confidence = min(
            1.0,
            honest_score + 0.02
        )

        if honest_score >= 0.90:

            recommendation = (
                "Handwriting is highly consistent with the reference."
            )

        elif honest_score >= 0.75:

            recommendation = (
                "Manual review is recommended."
            )

        else:

            recommendation = (
                "Significant handwriting differences detected."
            )

        return {

            "honest_score": honest_score,

            "confidence": confidence,

            "recommendation": recommendation

        }