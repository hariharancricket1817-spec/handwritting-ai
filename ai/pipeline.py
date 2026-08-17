from ai.pdf_converter import convert_pdf_to_images
from ai.preprocess import preprocess_folder
from ai.handwriting_region import HandwritingRegionDetector
from ai.line_segmenter import LineSegmenter
from ai.line_embedding import LineEmbeddingExtractor
from ai.verifier import HandwritingVerifier
from ai.writer_profile import WriterProfile
from ai.profile_compare import ProfileComparator
from database.profile_db import WriterProfileDB
from database.report_db import ReportDB
from database.reference_manager import ReferenceManager


class HandwritingPipeline:

    def __init__(self):

        self.region = HandwritingRegionDetector()
        self.segmenter = LineSegmenter()
        self.embedding = LineEmbeddingExtractor()

        # NEW
        self.writer_profile = WriterProfile()
        self.profile_compare = ProfileComparator()

        self.verifier = HandwritingVerifier()


        # Database
        self.profile_db = WriterProfileDB()
        self.report_db = ReportDB()
        self.reference_manager = ReferenceManager()

    def verify(
        self,
        student_id,
        assignment_pdf
    ):

        print("\n==========================================")
        print("      AI HANDWRITING VERIFICATION")
        print("==========================================\n")

        reference_pdf = self.reference_manager.get_latest_reference(
            student_id
        )

        if reference_pdf is None:
            raise FileNotFoundError(
                f"No yearly reference found for {student_id}"
            )

        print(f"Using Reference : {reference_pdf}")

        # ==================================================
        # STEP 1 : PDF CONVERSION
        # ==================================================

        print("[STEP 1] Converting PDFs...")

        convert_pdf_to_images(
            reference_pdf,
            f"temp/reference/{student_id}"
        )

        convert_pdf_to_images(
            assignment_pdf,
            f"temp/assignment/{student_id}"
        )

        # ==================================================
        # STEP 2 : PREPROCESSING
        # ==================================================

        print("[STEP 2] Preprocessing Images...")

        preprocess_folder(
            f"temp/reference/{student_id}",
            f"processed/reference/{student_id}"
        )

        preprocess_folder(
            f"temp/assignment/{student_id}",
            f"processed/assignment/{student_id}"
        )

        # ==================================================
        # STEP 3 : HANDWRITING REGION DETECTION
        # ==================================================

        print("[STEP 3] Detecting Handwriting...")

        self.region.process_folder(
            f"processed/reference/{student_id}",
            f"processed/reference/{student_id}/regions"
        )

        self.region.process_folder(
            f"processed/assignment/{student_id}",
            f"processed/assignment/{student_id}/regions"
        )

        # ==================================================
        # STEP 4 : LINE SEGMENTATION
        # ==================================================

        print("[STEP 4] Segmenting Lines...")

        self.segmenter.process_folder(
            f"processed/reference/{student_id}/regions",
            f"processed/reference/{student_id}/lines"
        )

        self.segmenter.process_folder(
            f"processed/assignment/{student_id}/regions",
            f"processed/assignment/{student_id}/lines"
        )

        # ==================================================
        # STEP 5 : FEATURE EXTRACTION
        # ==================================================

        print("[STEP 5] Extracting Deep Features...")

        reference_embeddings = self.embedding.process_folder(
            f"processed/reference/{student_id}/lines",
            f"embeddings/reference/{student_id}"
        )

        assignment_embeddings = self.embedding.process_folder(
            f"processed/assignment/{student_id}/lines",
            f"embeddings/assignment/{student_id}"
        )

        # ==================================================
        # STEP 5.5 : WRITER PROFILE
        # ==================================================

        print("[STEP 5.5] Building Writer Profile...")

        reference_profile = self.writer_profile.build(
            reference_embeddings
        )

        assignment_profile = self.writer_profile.build(
            assignment_embeddings
        )

        profile_similarity = self.profile_compare.compare(
            reference_profile,
            assignment_profile
        )
        print("[STEP 5.6] Saving Writer Profile...")

        self.profile_db.save_profile(
        student_id,
        reference_profile
)

        print(
            f"Writer Profile Similarity : {profile_similarity * 100:.2f}%"
        )

        # ==================================================
        # IMAGE PATHS
        # ==================================================

        reference_images = [
            item["image_path"]
            for item in reference_embeddings
        ]

        assignment_images = [
            item["image_path"]
            for item in assignment_embeddings
        ]

        # ==================================================
        # STEP 6 : AI VERIFICATION
        # ==================================================

        print("[STEP 6] Running AI Verification...")

        report = self.verifier.verify(

            student_id,

            reference_embeddings,

            assignment_embeddings,

            reference_images,

            assignment_images,

            profile_similarity

        )
        print("[STEP 6.5] Saving Verification Report...")

        self.report_db.save_report(report)

        # ==================================================
        # FINAL REPORT
        # ==================================================

        print("\n==========================================")
        print("            AI REPORT")
        print("==========================================")

        print(f"Student ID        : {report['student_id']}")
        print(f"Deep Similarity   : {report['deep_similarity']:.2f}%")
        print(f"Traditional Score : {report['traditional_similarity']:.2f}%")
        print(f"Honest Score      : {report['honest_score']:.2f}%")
        print(f"Confidence        : {report['confidence']:.2f}%")
        print(f"Decision          : {report['decision']}")
        print(f"Matched Lines     : {report['matched_lines']}/{report['total_lines']}")

        print("\nRecommendation:")
        print(report["recommendation"])

        print("\nPage Analysis:")

        for page in report["page_analysis"]:

            print(
                f"  {page['page']} -> "
                f"{page['similarity']:.2f}% "
                f"({page['status']})"
            )

        if report["suspicious_pages"]:

            print("\nSuspicious Pages:")

            for page in report["suspicious_pages"]:

                print(f"  - {page}")

        else:

            print("\nSuspicious Pages : None")

        print("\n==========================================\n")

        return report