from ai.handwriting_compare import HandwritingComparator
from ai.traditional_features import TraditionalFeatureExtractor
from ai.traditional_compare import TraditionalComparator
from ai.feature_fusion import FeatureFusion
from ai.decision_engine import DecisionEngine
from ai.report_generator import ReportGenerator


class HandwritingVerifier:

    def __init__(self):

        self.deep_compare = HandwritingComparator()
        self.traditional = TraditionalFeatureExtractor()
        self.traditional_compare = TraditionalComparator()
        self.fusion = FeatureFusion()
        self.decision = DecisionEngine()
        self.report = ReportGenerator()

    def verify(
        self,
        student_id,
        reference_embeddings,
        assignment_embeddings,
        reference_line_images,
        assignment_line_images,
        profile_similarity=1.0
    ):

        print("\n========== AI VERIFIER ==========\n")

        # ==========================================
        # STEP 1 : Deep Learning Similarity
        # ==========================================

        deep_result = self.deep_compare.compare(
            reference_embeddings,
            assignment_embeddings
        )

        # ==========================================
        # STEP 2 : Traditional Features
        # ==========================================

        reference_features = []
        assignment_features = []

        for img in reference_line_images:
            reference_features.append(
                self.traditional.extract(img)
            )

        for img in assignment_line_images:
            assignment_features.append(
                self.traditional.extract(img)
            )

        matched_lines = min(
            len(reference_features),
            len(assignment_features)
        )

        traditional_scores = []

        for i in range(matched_lines):

            score, _ = self.traditional_compare.compare(
                reference_features[i],
                assignment_features[i]
            )

            traditional_scores.append(score)

        if traditional_scores:
            traditional_similarity = (
                sum(traditional_scores)
                / len(traditional_scores)
            )
        else:
            traditional_similarity = 0.0

        # ==========================================
        # STEP 3 : Feature Fusion
        # ==========================================

        fusion_result = self.fusion.calculate_score(
            deep_result["average_similarity"],
            traditional_similarity
        )

        base_score = fusion_result["honest_score"]

        # ==========================================
        # STEP 4 : Writer Profile Fusion
        # ==========================================

        final_score = (
            0.70 * base_score +
            0.30 * profile_similarity
        )

        final_score = min(1.0, final_score)

        confidence = min(
            1.0,
            fusion_result["confidence"] * 0.80 +
            profile_similarity * 0.20
        )

        # Update fusion result with final values
        fusion_result["honest_score"] = final_score
        fusion_result["confidence"] = confidence

        if final_score >= 0.90:
            fusion_result["recommendation"] = (
                "Handwriting is highly consistent with the reference."
            )

        elif final_score >= 0.75:
            fusion_result["recommendation"] = (
                "Manual review is recommended."
            )

        else:
            fusion_result["recommendation"] = (
                "Significant handwriting differences detected."
            )

        # ==========================================
        # STEP 5 : Decision
        # ==========================================

        decision = self.decision.decide(final_score)

        # ==========================================
        # STEP 6 : Generate Report
        # ==========================================

        report = self.report.generate(

            student_id,

            deep_result,

            traditional_similarity,

            fusion_result,

            decision,

            matched_lines,

            deep_result["page_similarity"],

            len(reference_line_images)

        )

        return report