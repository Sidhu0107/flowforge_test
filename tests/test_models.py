"""Unit tests for Student model."""
import pytest
from pydantic import ValidationError

from app.models import Student
from app.schemas import StudentCreate, StudentUpdate


class TestStudentModel:
    """Tests for the Student model."""

    def test_student_creation_with_valid_data(self):
        """Test creating a student with valid data."""
        student = Student(
            name="John Doe",
            email="john.doe@example.com",
            course="Computer Science",
            year=1,
            mobile_number="1234567890",
        )
        assert student.name == "John Doe"
        assert student.email == "john.doe@example.com"
        assert student.course == "Computer Science"
        assert student.year == 1
        assert student.mobile_number == "1234567890"

    def test_student_with_min_year(self):
        """Test student with minimum valid year."""
        student = Student(
            name="Test Student",
            email="test@example.com",
            course="Test Course",
            year=1,
            mobile_number="1234567890",
        )
        assert student.year == 1

    def test_student_with_max_year(self):
        """Test student with maximum valid year."""
        student = Student(
            name="Test Student",
            email="test@example.com",
            course="Test Course",
            year=8,
            mobile_number="1234567890",
        )
        assert student.year == 8

    def test_student_with_various_valid_years(self):
        """Test student creation with various valid years."""
        for year in range(1, 9):
            student = Student(
                name="Test Student",
                email=f"test{year}@example.com",
                course="Test Course",
                year=year,
                mobile_number="1234567890",
            )
            assert student.year == year


class TestStudentCreateSchema:
    """Tests for StudentCreate schema."""

    def test_valid_student_create(self):
        """Test valid student creation schema."""
        data = StudentCreate(
            name="John Doe",
            email="john.doe@example.com",
            course="Computer Science",
            year=3,
            mobile_number="1234567890",
        )
        assert data.name == "John Doe"
        assert data.email == "john.doe@example.com"

    def test_invalid_email_format(self):
        """Test that invalid email format raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            StudentCreate(
                name="John Doe",
                email="invalid-email",
                course="Computer Science",
                year=1,
                mobile_number="1234567890",
            )
        assert "email" in str(exc_info.value)

    def test_empty_name(self):
        """Test that empty name raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            StudentCreate(
                name="",
                email="john@example.com",
                course="Computer Science",
                year=1,
                mobile_number="1234567890",
            )
        assert "name" in str(exc_info.value)


class TestStudentUpdateSchema:
    """Tests for StudentUpdate schema."""

    def test_partial_update_with_name_only(self):
        """Test partial update with only name."""
        data = StudentUpdate(name="New Name")
        assert data.name == "New Name"
        assert data.email is None
        assert data.course is None

    def test_partial_update_with_email_only(self):
        """Test partial update with only email."""
        data = StudentUpdate(email="new@example.com")
        assert data.email == "new@example.com"
        assert data.name is None

    def test_empty_update(self):
        """Test update with no fields set."""
        data = StudentUpdate()
        assert data.name is None
        assert data.email is None
        assert data.course is None
        assert data.year is None

    def test_invalid_year_in_update(self):
        """Test that invalid year in update raises ValidationError."""
        with pytest.raises(ValidationError) as exc_info:
            StudentUpdate(year=15)
        assert "year" in str(exc_info.value)