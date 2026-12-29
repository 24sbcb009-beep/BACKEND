
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import SessionLocal, engine, Base
from models import Student
import crud

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Student request model
class StudentCreate(BaseModel):
    name: str
    email: str
    department: str


# CREATE - Add student
@app.post("/students")
def add_student(student: StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(
        db,
        student.name,
        student.email,
        student.department
    )


# READ - Get all students
@app.get("/students")
def read_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


# UPDATE - Update student
@app.put("/students/{student_id}")
def edit_student(
    student_id: int,
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    return crud.update_student(
        db,
        student_id,
        student.name,
        student.email,
        student.department
    )


# DELETE - Delete student
@app.delete("/students/{student_id}")
def remove_student(student_id: int, db: Session = Depends(get_db)):
    return crud.delete_student(db, student_id)
