"""API routes for Student resources."""
import logging

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlmodel import Session

from app.crud import (
    create_student,
    delete_student,
    get_all_students,
    get_student_by_id,
    update_student,
)
from app.database import get_session
from app.errors import (
    EmailAlreadyExistsError,
    ErrorCode,
    InvalidYearError,
    StudentNotFoundError,
)
from app.schemas import (
    APIResponse,
    ErrorResponse,
    StudentCreate,
    StudentResponse,
    StudentUpdate,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/students", tags=["students"])


@router.post(
    "",
    response_model=APIResponse[StudentResponse],
    status_code=status.HTTP_201_CREATED,
    responses={
        201: {"description": "Student created successfully"},
        400: {"description": "Validation error"},
        409: {"description": "Email already exists"},
    },
)
def create_student_endpoint(
    student_data: StudentCreate,
    session: Session = Depends(get_session),
) -> APIResponse[StudentResponse]:
    """Create a new student.

    Args:
        student_data: The student data to create.
        session: Database session.

    Returns:
        API response with the created student.
    """
    try:
        student = create_student(session, student_data)
        return APIResponse(data=StudentResponse.model_validate(student))
    except EmailAlreadyExistsError as e:
        logger.error(f"Failed to create student: {e}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"error": ErrorCode.EMAIL_ALREADY_EXISTS.value},
        )


@router.get(
    "/{student_id}",
    response_model=APIResponse[StudentResponse],
    responses={
        200: {"description": "Student found"},
        404: {"description": "Student not found"},
    },
)
def get_student_endpoint(
    student_id: int,
    session: Session = Depends(get_session),
) -> APIResponse[StudentResponse]:
    """Retrieve a student by ID.

    Args:
        student_id: The ID of the student to retrieve.
        session: Database session.

    Returns:
        API response with the student data.
    """
    try:
        student = get_student_by_id(session, student_id)
        return APIResponse(data=StudentResponse.model_validate(student))
    except StudentNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": ErrorCode.STUDENT_NOT_FOUND.value},
        )


@router.get(
    "",
    response_model=APIResponse[list[StudentResponse]],
    responses={
        200: {"description": "List of students"},
    },
)
def list_students_endpoint(
    session: Session = Depends(get_session),
) -> APIResponse[list[StudentResponse]]:
    """Retrieve all students.

    Args:
        session: Database session.

    Returns:
        API response with a list of all students.
    """
    students = get_all_students(session)
    return APIResponse(data=[StudentResponse.model_validate(s) for s in students])


@router.put(
    "/{student_id}",
    response_model=APIResponse[StudentResponse],
    responses={
        200: {"description": "Student updated successfully"},
        404: {"description": "Student not found"},
        409: {"description": "Email already exists"},
    },
)
def update_student_endpoint(
    student_id: int,
    student_data: StudentUpdate,
    session: Session = Depends(get_session),
) -> APIResponse[StudentResponse]:
    """Update an existing student.

    Args:
        student_id: The ID of the student to update.
        student_data: The updated student data.
        session: Database session.

    Returns:
        API response with the updated student.
    """
    try:
        student = update_student(session, student_id, student_data)
        return APIResponse(data=StudentResponse.model_validate(student))
    except StudentNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": ErrorCode.STUDENT_NOT_FOUND.value},
        )
    except EmailAlreadyExistsError as e:
        logger.error(f"Failed to update student: {e}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"error": ErrorCode.EMAIL_ALREADY_EXISTS.value},
        )


@router.delete(
    "/{student_id}",
    response_model=APIResponse[None],
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "Student deleted successfully"},
        404: {"description": "Student not found"},
    },
)
def delete_student_endpoint(
    student_id: int,
    session: Session = Depends(get_session),
) -> APIResponse[None]:
    """Delete a student.

    Args:
        student_id: The ID of the student to delete.
        session: Database session.

    Returns:
        API response indicating success.
    """
    try:
        delete_student(session, student_id)
        return APIResponse(data=None)
    except StudentNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": ErrorCode.STUDENT_NOT_FOUND.value},
        )