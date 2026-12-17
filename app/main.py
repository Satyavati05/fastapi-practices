from fastapi import FastAPI

app = FastAPI(
    title = "Student Management API",
    description = "An api to manage student records",
    version = "1.0.0"
)

students = [
    {"id":1,"name":"Annu","age":22},
    {"id":2,"name":"Ram","age":19},
    {"id":3,"name":"Sita","age":18}
]

@app.get("/")
def home():
    return {
        "message": "Welcome to the Student Management API !",
        "status" : "Success"
    }
@app.get("/students")
def get_students():
    return students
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
def add_students(student:dict):
    students.append(student)

    return {
        "message": "Student added successfully!",
        "student":student
    }
@app.put("/students/{student_id}")  #dynamic path parameter
def update_student(student_id:int,updated_student:dict):  #funct. parameter
    for student in students:
        if student["id"] == student_id:
            student["name"] = updated_student["name"]
            student["age"] = updated_student["age"]

            return{
                "message":"Student updated successfully",
                "student":student
            }
    return{"message":"Student not found"}

@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            return{
                "message":"Student deleted successfully",
                "student" :student
            }
    return {
        "message":"Student not found"
    }