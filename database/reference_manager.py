import os
from datetime import datetime


class ReferenceManager:

    def __init__(self, base_folder=None):

        # Always point to the AI project folder
        if base_folder is None:

            project_root = os.path.dirname(
                os.path.dirname(os.path.abspath(__file__))
            )

            base_folder = os.path.join(
                project_root,
                "uploads",
                "reference"
            )

        self.base_folder = base_folder

    # ----------------------------------------
    # Save New Reference
    # ----------------------------------------

    def save_reference(
        self,
        student_id,
        pdf_path,
        year=None
    ):

        if year is None:
            year = datetime.now().year

        student_folder = os.path.join(
            self.base_folder,
            student_id,
            str(year)
        )

        os.makedirs(student_folder, exist_ok=True)

        destination = os.path.join(
            student_folder,
            "reference.pdf"
        )

        with open(pdf_path, "rb") as src:
            with open(destination, "wb") as dst:
                dst.write(src.read())

        return destination

    # ----------------------------------------
    # Get Specific Year Reference
    # ----------------------------------------

    def get_reference_by_year(
        self,
        student_id,
        year
    ):

        path = os.path.join(
            self.base_folder,
            student_id,
            str(year),
            "reference.pdf"
        )

        print("\nChecking Reference File:")
        print(path)

        if os.path.exists(path):
            return path

        return None

    # ----------------------------------------
    # Get Latest Reference
    # ----------------------------------------

    def get_latest_reference(
        self,
        student_id
    ):

        student_folder = os.path.join(
            self.base_folder,
            student_id
        )

        print("\n========== REFERENCE MANAGER ==========")
        print("Current Working Directory :", os.getcwd())
        print("Base Folder :", self.base_folder)
        print("Student Folder :", student_folder)
        print("Folder Exists :", os.path.exists(student_folder))

        if not os.path.exists(student_folder):
            return None

        years = []

        for folder in os.listdir(student_folder):

            if folder.isdigit():
                years.append(int(folder))

        print("Available Years :", years)

        if len(years) == 0:
            return None

        latest_year = max(years)

        print("Latest Year :", latest_year)

        return self.get_reference_by_year(
            student_id,
            latest_year
        )

    # ----------------------------------------
    # List All Versions
    # ----------------------------------------

    def list_versions(
        self,
        student_id
    ):

        student_folder = os.path.join(
            self.base_folder,
            student_id
        )

        if not os.path.exists(student_folder):
            return []

        versions = []

        for folder in sorted(os.listdir(student_folder)):

            reference = self.get_reference_by_year(
                student_id,
                folder
            )

            if reference:

                versions.append({
                    "year": folder,
                    "path": reference
                })

        return versions