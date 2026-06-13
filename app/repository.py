"""Repository layer for database operations."""
import logging
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models import Student

logger = logging.getLogger(__name__)


class StudentRepository:
    """Repository for student database operations."""
    
    def __init__(self, session: Session):
        self.session = session
    
    def create(self, student_name: str, email: str, course: str, year: int, mobile_number: str) -> Student:
        """Create a new student record."""
        logger.info(f"Creating student with email: {email}")
        student = Student(
            student_name=student_name,
            email=email,
            course=course,
            year=year,
            mobile_number=mobile_number,
        )
        try:
            self.session.add(student)
            self.session.commit()
            self.session.refresh(student)
            logger.info(f"Created student with ID: {student.student_id}")
            return student
        except IntegrityError as e:
            self.session.rollback()
            logger.error(f"Failed to create student: {e}")
            raise
    
    def get_by_id(self, student_id: int) -> Optional[Student]:
        """Retrieve a student by ID."""
        logger.debug(f"Fetching student with ID: {student_id}")
        return self.session.query(Student).filter(Student.student_id == student_id).first()
    
    def get_all(self) -> list[Student]:
        """Retrieve all students."""
        logger.debug("Fetching all students")
        return self.session.query(Student).order_by(Student.student_id).all()
    
    def update(self, student_id: int, **kwargs) -> Optional[Student]:
        """Update an existing student."""
        logger.info(f"Updating student with ID: {student_id}")
        student = self.get_by_id(student_id)
        if not student:
            return None
        
        for key, value in kwargs.items():
            if value is not None:
                setattr(student, key, value)
        
        try:
            self.session.commit()
            self.session.refresh(student)
            logger.info(f"Updated student with ID: {student_id}")
            return student
        except IntegrityError as e:
            self.session.rollback()
            logger.error(f"Failed to update student: {e}")
            raise
    
    def delete(self, student_id: int) -> bool:
        """Delete a student by ID."""
        logger.info(f"Deleting student with ID: {student_id}")
        student = self.get_by_id(student_id)
        if not student:
            return False
        
        self.session.delete(student)
        self.session.commit()
        logger.info(f"Deleted student with ID: {student_id}")
        return True
    
    def email_exists(self, email: str, exclude_id: Optional[int] = None) -> bool:
        """Check if an email already exists."""
        query = self.session.query(Student).filter(Student.email == email)
        if exclude_id:
            query = query.filter(Student.student_id != exclude_id)
        return query.first() is not None