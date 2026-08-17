from datetime import datetime


class ReportGenerator:

    def generate(
        self,
        student_id,
        deep_result,
        traditional_similarity,
        fusion_result,
        decision,
        matched_lines,
        page_similarity,
        total_lines
    ):

        page_analysis = []
        suspicious_pages = []

        for page, score in page_similarity.items():

            similarity = round(score * 100, 2)

            if similarity >= 85:
                status = "GENUINE"

            elif similarity >= 70:
                status = "REVIEW"

            else:
                status = "SUSPICIOUS"
                suspicious_pages.append(page)

            page_analysis.append({

                "page": page,

                "similarity": similarity,

                "status": status

            })

        return {

            "student_id": student_id,

            "created_at": datetime.now(),

            "deep_similarity": round(
                deep_result["average_similarity"] * 100,
                2
            ),

            "traditional_similarity": round(
                traditional_similarity * 100,
                2
            ),

            "honest_score": round(
                fusion_result["honest_score"] * 100,
                2
            ),

            "confidence": round(
                fusion_result["confidence"] * 100,
                2
            ),

            "decision": decision,

            "matched_lines": matched_lines,

            "total_lines": total_lines,

            "recommendation": fusion_result["recommendation"],

            "page_analysis": page_analysis,

            "suspicious_pages": suspicious_pages

        }