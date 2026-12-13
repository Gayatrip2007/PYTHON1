
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Student class
class Student(BaseModel):
    roll_no: int
    name: str
    std: int
    marks: float

# List to store students
students = []

# CREATE
@app.post("/students/")
async def create_student(student: Student):

    for s in students:
        if s.roll_no == student.roll_no:
            return {"error": "Student already exists"}

    students.append(student)

    return {
        "message": "Student added successfully",
        "student": student
    }

# READ ALL STUDENTS
@app.get("/students/")
async def read_students():

    return students

# READ SINGLE STUDENT
@app.get("/students/{roll_no}")
async def read_student(roll_no: int):

    for s in students:
        if s.roll_no == roll_no:
            return s

    return {"error": "Student not found"}

# UPDATE
@app.put("/students/{roll_no}")
async def update_student(roll_no: int, student: Student):

    for i, s in enumerate(students):

        if s.roll_no == roll_no:
            students[i] = student

            return {
                "message": "Student updated successfully",
                "student": student
            }

    return {"error": "Student not found"}

# DELETE
@app.delete("/students/{roll_no}")
async def delete_student(roll_no: int):

    for s in students:

        if s.roll_no == roll_no:
            students.remove(s)

            return {"message": "Student deleted successfully"}

    return {"error": "Student not found"}