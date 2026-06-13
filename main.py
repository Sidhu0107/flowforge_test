from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from fastapi.responses import Response
from database import SessionLocal, engine, Base
import models
from schemas import StudentCreate, StudentUpdate, Student
from crud import create_student, get_student, get_students, update_student, delete_student

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/students", response_model=Student, status_code=201)
async def create_student_endpoint(student: StudentCreate, db: Session = Depends(get_db)):
    db_student = create_student(db, student)
    if db_student is None:
        raise HTTPException(status_code=409, detail="Email already registered")
    return db_student

@app.get("/students/{student_id}", response_model=Student)
async def get_student_endpoint(student_id: int, db: Session = Depends(get_db)):
    db_student = get_student(db, student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student

@app.get("/students", response_model=list[Student])
async def get_students_endpoint(db: Session = Depends(get_db)):
    return get_students(db)

@app.put("/students/{student_id}", response_model=Student)
async def update_student_endpoint(student_id: int, student: StudentUpdate, db: Session = Depends(get_db)):
    db_student = update_student(db, student_id, student)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student

@app.delete("/students/{student_id}", status_code=204)
async def delete_student_endpoint(student_id: int, db: Session = Depends(get_db)):
    if not delete_student(db, student_id):
        raise HTTPException(status_code=404, detail="Student not found")
    return Response(status_code=204)