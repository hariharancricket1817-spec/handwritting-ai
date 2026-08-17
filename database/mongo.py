from pymongo import MongoClient

# Local MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")

# Database Name
db = client["ai_handwriting_verification"]

print("MongoDB Connected Successfully")