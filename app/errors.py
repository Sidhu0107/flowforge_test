"""Custom exceptions and error codes for the API."""
from enum import Enum


class ErrorCode(str, Enum):
    """Enumeration of API error codes."""

    STUDENT_NOT_FOUND = "STUDENT_NOT_FOUND"
    INVALID_YEAR = "INVALID_YEAR"
    EMAIL_ALREADY_EXISTS = "EMAIL_ALREADY_EXISTS"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    INTERNAL_ERROR = "INTERNAL_ERROR"


class StudentNotFoundError(Exception):
    """Raised when a student is not found."""

    def __init__(self, student_id: int):
        self.student_id = student_id
        super().__init__(f"Student with id {student_id} not found")


class InvalidYearError(Exception):
    """Raised when an invalid year is provided."""

    def __init__(self, year: int):
        self.year = year
        super().__init__(f"Invalid year: {year}. Must be between 1 and 8.")


class EmailAlreadyExistsError(Exception):
    """Raised when attempting to create/update a student with an existing email."""

    def __init__(self, email: str):
        self.email = email
        super().__init__(f"Email '{email}' already exists in the system.")