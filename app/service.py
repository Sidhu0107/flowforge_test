"""Service layer for business logic."""
import logging
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.repository import StudentRepository
from app.schemas import StudentCreate, StudentUpdate, StudentResponse

logger = logging.getLogger(__name__)


class StudentService:
    """Service for student business logic."""
    
    def __init__(self, session: Session):
        self.repository = StudentRepository(session)
    
    def create_student(self, data: StudentCreate) -> StudentResponse:
        """Create a new student with business validation."""
        logger.info(f"Service: Creating student with email: {data.email}")
        
        if self.repository.email_exists(data.email):
            logger.warning(f"Email already exists: {data.email}")
            raise ValueError(f"Email '{data.email}' is already registered")
        
        try:
            student = self.repository.create(
                student_name=data.student_name,
                email=data.email,
                course=data.course,
                year=data.year,
                mobile_number=data.mobile_number,
            )
            return StudentResponse.model_validate(student)
        except IntegrityError:
            raise ValueError(f"Email '{data.email}' is already registered")
    
    def get_student(self, student_id: int) -> Optional[StudentResponse]:
        """Get a student by ID."""
        logger.info(f"Service: Getting student with ID: {student_id}")
        student = self.repository.get_by_id(student_id)
        if not student:
            logger.warning(f"Student not found: {student_id}")
            return None
        return StudentResponse.model_validate(student)
    
    def get_all_students(self) -> list[StudentResponse]:
        """Get all students."""
        logger.info("Service: Getting all students")
        students = self.repository.get_all()
        return [StudentResponse.model_validate(s) for s in students]
    
    def update_student(self, student_id: int, data: StudentUpdate) -> Optional[StudentResponse]:
        """Update a student with business validation."""
        logger.info(f"Service: Updating student with ID: {student_id}")
        
        existing = self.repository.get_by_id(student_id)
        if not existing:
            logger.warning(f"Student not found for update: {student_id}")
            return None
        
        update_data = data.model_dump(exclude_unset=True)
        
        if "email" in update_data and update_data["email"]:
            if self.repository.email_exists(update_data["email"], exclude_id=student_id):
                logger.warning(f"Email already exists: {update_data['email']}")
                raise ValueError(f"Email '{update_data['email']}' is already registered")
        
        try:
            student = self.repository.update(student_id, **update_data)
            if student:
                return StudentResponse.model_validate(student)
            return None
        except IntegrityError:
            raise ValueError(f"Email '{data.email}' is already registered")
    
    def delete_student(self, student_id: int) -> bool:
        """Delete a student."""
        logger.info(f"Service: Deleting student with ID: {student_id}")
        success = self.repository.delete(student_id)
        if not success:
            logger.warning(f"Student not found for deletion: {student_id}")
        return success