from database.db import students

student = {
    "student_id": "23CSE001",
    "student_name": "Hariharan"
}

students.insert_one(student)

print("Student Inserted Successfully")