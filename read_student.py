from database.db import students

for student in students.find():
    print(student)