
from app.database import SessionLocal
from app.models import Student
from sqlalchemy import select

# 1. Create a database session
db = SessionLocal()

try:
    # 2. Prepare a query using the Student model
    statement = select(Student)

    # 3. Execute the query
    students = db.scalars(statement).all()

    # 4. Display student records
    for student in students:
        print(student.id, student.name, student.age)

finally:
    # 5. Close the session
    db.close()
