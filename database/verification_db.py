from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017")

db = client["handwriting_ai"]

verification_collection = db["verification_reports"]


def save_report(report):

    report["created_at"] = datetime.now()

    result = verification_collection.insert_one(report)

    return str(result.inserted_id)


def get_student_reports(student_id):

    return list(

        verification_collection.find(

            {"student_id": student_id},

            {"_id": 0}

        )

    )