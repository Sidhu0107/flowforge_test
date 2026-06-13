"""API routes for student endpoints."""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.service import StudentService
from app.schemas import StudentCreate, StudentUpdate, StudentResponse, StudentListResponse

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/students", tags=["students"])


def get_student_service(session: Session = Depends(get_db)) -> StudentService:
    """Dependency to get student service."""
    return StudentService(session)


@router.post(
    "",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new student",
    description="Create a new student record with the provided details.",
)
def create_student(
    data: StudentCreate,
    service: StudentService = Depends(get_student_service),
) -> StudentResponse:
    """Create a new student record."""
    logger.info(f"POST /students - Creating student with email: {data.email}")
    try:
        return service.create_student(data)
    except ValueError as e:
        logger.error(f"Failed to create student: {e}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Get a student by ID",
    description="Retrieve a student's details by their ID.",
)
def get_student(
    student_id: int,
    service: StudentService = Depends(get_student_service),
) -> StudentResponse:
    """Get a student by ID."""
    logger.info(f"GET /students/{student_id}")
    student = service.get_student(student_id)
    if not student:
        logger.warning(f"Student not found: {student_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found",
        )
    return student


@router.get(
    "",
    response_model=StudentListResponse,
    summary="Get all students",
    description="Retrieve a list of all students in the system.",
)
def get_all_students(
    service: StudentService = Depends(get_student_service),
) -> StudentListResponse:
    """Get all students."""
    logger.info("GET /students - Fetching all students")
    students = service.get_all_students()
    return StudentListResponse(students=students)


@router.put(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Update a student",
    description="Update an existing student's details.",
)
def update_student(
    student_id: int,
    data: StudentUpdate,
    service: StudentService = Depends(get_student_service),
) -> StudentResponse:
    """Update a student record."""
    logger.info(f"PUT /students/{student_id}")
    try:
        student = service.update_student(student_id, data)
        if not student:
            logger.warning(f"Student not found for update: {student_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Student with ID {student_id} not found",
            )
        return student
    except ValueError as e:
        logger.error(f"Failed to update student: {e}")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a student",
    description="Delete a student record by ID.",
)
def delete_student(
    student_id: int,
    service: StudentService = Depends(get_student_service),
) -> None:
    """Delete a student record."""
    logger.info(f"DELETE /students/{student_id}")
    success = service.delete_student(student_id)
    if not success:
        logger.warning(f"Student not found for deletion: {student_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found",
        )