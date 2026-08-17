from pymongo import MongoClient
from config import MONGO_URI, DATABASE_NAME

client = MongoClient(MONGO_URI)

db = client[DATABASE_NAME]

students = db["students"]
reference_samples = db["reference_samples"]
assignment_verification = db["assignment_verification"]