"""CRUD operations for Student resources."""
import logging
from typing import Optional

from sqlmodel import Session, select

from app.errors import EmailAlreadyExistsError, StudentNotFoundError
from app.models import Student
from app.schemas import StudentCreate, StudentUpdate

logger = logging.getLogger(__name__)


def get_student_by_id(session: Session, student_id: int) -> Student:
    """Retrieve a student by ID.

    Args:
        session: Database session.
        student_id: The ID of the student to retrieve.

    Returns:
        The student object.

    Raises:
        StudentNotFoundError: If no student with the given ID exists.
    """
    student = session.get(Student, student_id)
    if not student:
        logger.warning(f"Student not found with id: {student_id}")
        raise StudentNotFoundError(student_id)
    logger.info(f"Retrieved student: id={student_id}, name={student.name}")
    return student


def get_all_students(session: Session) -> list[Student]:
    """Retrieve all students.

    Args:
        session: Database session.

    Returns:
        List of all students.
    """
    students = session.exec(select(Student)).all()
    logger.info(f"Retrieved {len(students)} students")
    return list(students)


def create_student(session: Session, student_data: StudentCreate) -> Student:
    """Create a new student.

    Args:
        session: Database session.
        student_data: The student data to create.

    Returns:
        The created student object.

    Raises:
        EmailAlreadyExistsError: If the email already exists.
    """
    existing = session.exec(
        select(Student).where(Student.email == student_data.email)
    ).first()
    if existing:
        logger.warning(f"Email already exists: {student_data.email}")
        raise EmailAlreadyExistsError(student_data.email)

    student = Student(**student_data.model_dump())
    session.add(student)
    session.commit()
    session.refresh(student)
    logger.info(f"Created student: id={student.id}, name={student.name}, email={student.email}")
    return student


def update_student(
    session: Session, student_id: int, student_data: StudentUpdate
) -> Student:
    """Update an existing student.

    Args:
        session: Database session.
        student_id: The ID of the student to update.
        student_data: The updated student data.

    Returns:
        The updated student object.

    Raises:
        StudentNotFoundError: If no student with the given ID exists.
        EmailAlreadyExistsError: If the new email already belongs to another student.
    """
    student = get_student_by_id(session, student_id)

    update_data = student_data.model_dump(exclude_unset=True)

    if "email" in update_data:
        existing = session.exec(
            select(Student).where(
                Student.email == update_data["email"],
                Student.id != student_id,
            )
        ).first()
        if existing:
            logger.warning(f"Email already exists: {update_data['email']}")
            raise EmailAlreadyExistsError(update_data["email"])

    for key, value in update_data.items():
        setattr(student, key, value)

    session.add(student)
    session.commit()
    session.refresh(student)
    logger.info(f"Updated student: id={student.id}, name={student.name}")
    return student


def delete_student(session: Session, student_id: int) -> None:
    """Delete a student.

    Args:
        session: Database session.
        student_id: The ID of the student to delete.

    Raises:
        StudentNotFoundError: If no student with the given ID exists.
    """
    student = get_student_by_id(session, student_id)
    session.delete(student)
    session.commit()
    logger.info(f"Deleted student: id={student_id}")