"""Unit tests for CRUD operations."""
import pytest
from sqlmodel import Session, select

from app.crud import (
    create_student,
    delete_student,
    get_all_students,
    get_student_by_id,
    update_student,
)
from app.errors import EmailAlreadyExistsError, StudentNotFoundError
from app.models import Student
from app.schemas import StudentCreate, StudentUpdate


class TestCreateStudent:
    """Tests for create_student function."""

    def test_create_student_success(self, test_session: Session):
        """Test successful student creation."""
        student_data = StudentCreate(
            name="John Doe",
            email="john.doe@example.com",
            course="Computer Science",
            year=1,
            mobile_number="1234567890",
        )
        student = create_student(test_session, student_data)

        assert student.id is not None
        assert student.name == "John Doe"
        assert student.email == "john.doe@example.com"
        assert student.course == "Computer Science"
        assert student.year == 1
        assert student.mobile_number == "1234567890"

    def test_create_student_persisted(self, test_session: Session):
        """Test that created student is persisted in database."""
        student_data = StudentCreate(
            name="Jane Doe",
            email="jane.doe@example.com",
            course="Mathematics",
            year=2,
            mobile_number="0987654321",
        )
        student = create_student(test_session, student_data)

        retrieved = test_session.get(Student, student.id)
        assert retrieved is not None
        assert retrieved.email == "jane.doe@example.com"

    def test_create_student_duplicate_email(self, test_session: Session):
        """Test that creating student with duplicate email raises error."""
        student_data = StudentCreate(
            name="John Doe",
            email="duplicate@example.com",
            course="Computer Science",
            year=1,
            mobile_number="1234567890",
        )
        create_student(test_session, student_data)

        with pytest.raises(EmailAlreadyExistsError) as exc_info:
            create_student(
                test_session,
                StudentCreate(
                    name="Jane Doe",
                    email="duplicate@example.com",
                    course="Mathematics",
                    year=2,
                    mobile_number="0987654321",
                ),
            )
        assert "duplicate@example.com" in str(exc_info.value)


class TestGetStudent:
    """Tests for get_student_by_id function."""

    def test_get_student_success(self, test_session: Session):
        """Test successful student retrieval."""
        student = Student(
            name="Test Student",
            email="test@example.com",
            course="Test Course",
            year=3,
            mobile_number="1234567890",
        )
        test_session.add(student)
        test_session.commit()
        test_session.refresh(student)

        retrieved = get_student_by_id(test_session, student.id)
        assert retrieved.id == student.id
        assert retrieved.email == "test@example.com"

    def test_get_student_not_found(self, test_session: Session):
        """Test that getting non-existent student raises error."""
        with pytest.raises(StudentNotFoundError) as exc_info:
            get_student_by_id(test_session, 9999)
        assert "9999" in str(exc_info.value)


class TestGetAllStudents:
    """Tests for get_all_students function."""

    def test_get_all_students_empty(self, test_session: Session):
        """Test listing students when database is empty."""
        students = get_all_students(test_session)
        assert students == []

    def test_get_all_students_multiple(self, test_session: Session):
        """Test listing multiple students."""
        student1 = Student(
            name="Student 1",
            email="student1@example.com",
            course="Course 1",
            year=1,
            mobile_number="1111111111",
        )
        student2 = Student(
            name="Student 2",
            email="student2@example.com",
            course="Course 2",
            year=2,
            mobile_number="2222222222",
        )
        test_session.add_all([student1, student2])
        test_session.commit()

        students = get_all_students(test_session)
        assert len(students) == 2


class TestUpdateStudent:
    """Tests for update_student function."""

    def test_update_student_success(self, test_session: Session):
        """Test successful student update."""
        student = Student(
            name="Original Name",
            email="original@example.com",
            course="Original Course",
            year=1,
            mobile_number="1234567890",
        )
        test_session.add(student)
        test_session.commit()
        test_session.refresh(student)

        update_data = StudentUpdate(name="Updated Name", year=2)
        updated = update_student(test_session, student.id, update_data)

        assert updated.name == "Updated Name"
        assert updated.year == 2
        assert updated.email == "original@example.com"

    def test_update_student_not_found(self, test_session: Session):
        """Test that updating non-existent student raises error."""
        update_data = StudentUpdate(name="New Name")
        with pytest.raises(StudentNotFoundError):
            update_student(test_session, 9999, update_data)

    def test_update_student_email_duplicate(self, test_session: Session):
        """Test that updating to duplicate email raises error."""
        student1 = Student(
            name="Student 1",
            email="student1@example.com",
            course="Course 1",
            year=1,
            mobile_number="1111111111",
        )
        student2 = Student(
            name="Student 2",
            email="student2@example.com",
            course="Course 2",
            year=2,
            mobile_number="2222222222",
        )
        test_session.add_all([student1, student2])
        test_session.commit()
        test_session.refresh(student1)

        update_data = StudentUpdate(email="student2@example.com")
        with pytest.raises(EmailAlreadyExistsError):
            update_student(test_session, student1.id, update_data)

    def test_update_student_same_email_allowed(self, test_session: Session):
        """Test that updating student with same email is allowed."""
        student = Student(
            name="Test Student",
            email="test@example.com",
            course="Test Course",
            year=1,
            mobile_number="1234567890",
        )
        test_session.add(student)
        test_session.commit()
        test_session.refresh(student)

        update_data = StudentUpdate(email="test@example.com", name="Updated Name")
        updated = update_student(test_session, student.id, update_data)
        assert updated.name == "Updated Name"


class TestDeleteStudent:
    """Tests for delete_student function."""

    def test_delete_student_success(self, test_session: Session):
        """Test successful student deletion."""
        student = Student(
            name="To Delete",
            email="delete@example.com",
            course="Test Course",
            year=1,
            mobile_number="1234567890",
        )
        test_session.add(student)
        test_session.commit()
        test_session.refresh(student)

        student_id = student.id
        delete_student(test_session, student_id)

        retrieved = test_session.get(Student, student_id)
        assert retrieved is None

    def test_delete_student_not_found(self, test_session: Session):
        """Test that deleting non-existent student raises error."""
        with pytest.raises(StudentNotFoundError):
            delete_student(test_session, 9999)