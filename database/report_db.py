from database.mongo import db


class ReportDB:

    def __init__(self):
        self.collection = db.verification_reports

    # -----------------------------
    # Save Report
    # -----------------------------
    def save_report(self, report):
        self.collection.insert_one(report)

    # -----------------------------
    # Student Reports
    # -----------------------------
    def get_reports(self, student_id):

        return list(

            self.collection.find(

                {"student_id": student_id},

                {"_id": 0}

            )

        )
      # ⭐ ADD THIS
    def get_all_reports(self):

        reports = list(
            self.collection.find({}, {"_id": 0})
        )

        return reports

    # -----------------------------
    # Staff Dashboard
    # -----------------------------
    def get_all_reports(self):

        return list(

            self.collection.find(

                {},

                {"_id": 0}

            )

        )