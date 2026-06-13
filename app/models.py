"""SQLAlchemy models for the yex application."""
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Student(Base):
    """Student database model."""
    
    __tablename__ = "students"
    
    student_id = Column(Integer, primary_key=True, autoincrement=True)
    student_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    course = Column(String(100), nullable=False)
    year = Column(Integer, nullable=False)
    mobile_number = Column(String(15), nullable=False)
    
    def __repr__(self) -> str:
        return f"<Student(id={self.student_id}, name={self.student_name}, email={self.email})>"