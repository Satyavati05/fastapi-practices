from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr
from app.database import get_connection
from app.schemas import StudentCreate
from app.auth import router as auth_router

def fetch_all_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return students

class StudentCreate(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(gt=0, lt=100)

class StudentUpdate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(gt=0, lt=100)

app = FastAPI(
    title = "Student Management API",
    description = "An api to manage student records",
    version = "1.0.0"
)

app.include_router(auth_router)


# students = [{"id":1,"name":"Annu","age":22},{"id":2,"name":"Ram","age":19},{"id":3,"name":"Sita","age":18}]

@app.get("/")
def home():
    return {
        "message": "Welcome to the Student Management API !",
        "status" : "Success"
    }
@app.get("/students")
def get_students():
    students = fetch_all_students()

    return {
         "message": "Students retrieved successfully",
        "students": students
    }
@app.get("/students/{student_id}")
def get_student(student_id:int):
    for student in students:
        if student["id"] == student_id:
            return {
                "message": "Student found!",
                "student" : student
            }
    return {
        "message": "Student not found"
    }


@app.post("/students")
def add_student(student: StudentCreate):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (id, name, age) VALUES (?, ?, ?)",
        (student.id, student.name, student.age)
    )

    conn.commit()
    conn.close()

    return {
        "message": "Student added successfully!",
        "student": student.model_dump()
    }


@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: StudentUpdate):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE students
        SET name = ?, age = ?
        WHERE id = ?
        """,
        (updated_student.name, updated_student.age, student_id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return {"message": "Student not found"}

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    conn.close()

    return {
        "message": "Student updated successfully!",
        "student": student
    }


@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return {
            "message": "Student not found"
        }

    conn.close()

    return {
        "message": "Student deleted successfully!",
        "student_id": student_id
    }
