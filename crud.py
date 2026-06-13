from sqlalchemy.orm import Session
from models import Student
from schemas import StudentCreate, StudentUpdate


def create_student(db: Session, student: StudentCreate):
    if db.query(Student).filter(Student.email == student.email).first():
        return None
    db_student = Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def get_student(db: Session, student_id: int):
    return db.query(Student).filter(Student.student_id == student_id).first()


def get_students(db: Session):
    return db.query(Student).all()


def update_student(db: Session, student_id: int, student: StudentUpdate):
    db_student = db.query(Student).filter(Student.student_id == student_id).first()
    if not db_student:
        return None
    for key, value in student.dict(exclude_unset=True).items():
        setattr(db_student, key, value)
    db.commit()
    db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int):
    db_student = db.query(Student).filter(Student.student_id == student_id).first()
    if not db_student:
        return False
    db.delete(db_student)
    db.commit()
    return True