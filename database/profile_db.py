from database.mongo import db


class WriterProfileDB:

    def __init__(self):
        self.collection = db.writer_profiles

    def save_profile(self, student_id, profile):

        self.collection.update_one(
            {"student_id": student_id},
            {
                "$set": {
                    "student_id": student_id,
                    "profile": profile
                }
            },
            upsert=True
        )

    def load_profile(self, student_id):

        return self.collection.find_one(
            {"student_id": student_id}
        )