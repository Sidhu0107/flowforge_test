"""Unit tests for the service layer."""
import pytest
from app.service import StudentService
from app.schemas import StudentCreate, StudentUpdate


class TestStudentService:
    """Tests for StudentService."""
    
    def test_create_student(self, test_session, sample_student_data):
        """Test creating a new student."""
        service = StudentService(test_session)
        data = StudentCreate(**sample_student_data)
        
        result = service.create_student(data)
        
        assert result.student_id is not None
        assert result.student_name == sample_student_data["student_name"]
        assert result.email == sample_student_data["email"]
        assert result.course == sample_student_data["course"]
        assert result.year == sample_student_data["year"]
        assert result.mobile_number == sample_student_data["mobile_number"]
    
    def test_create_student_duplicate_email(self, test_session, sample_student_data):
        """Test creating a student with duplicate email raises error."""
        service = StudentService(test_session)
        data = StudentCreate(**sample_student_data)
        
        service.create_student(data)
        
        with pytest.raises(ValueError, match="already registered"):
            service.create_student(data)
    
    def test_get_student(self, test_session, sample_student_data):
        """Test getting a student by ID."""
        service = StudentService(test_session)
        data = StudentCreate(**sample_student_data)
        created = service.create_student(data)
        
        result = service.get_student(created.student_id)
        
        assert result is not None
        assert result.student_id == created.student_id
        assert result.email == sample_student_data["email"]
    
    def test_get_student_not_found(self, test_session):
        """Test getting a non-existent student returns None."""
        service = StudentService(test_session)
        
        result = service.get_student(999)
        
        assert result is None
    
    def test_get_all_students(self, test_session, sample_student_data, another_student_data):
        """Test getting all students."""
        service = StudentService(test_session)
        
        service.create_student(StudentCreate(**sample_student_data))
        service.create_student(StudentCreate(**another_student_data))
        
        result = service.get_all_students()
        
        assert len(result) == 2
    
    def test_update_student(self, test_session, sample_student_data):
        """Test updating a student."""
        service = StudentService(test_session)
        data = StudentCreate(**sample_student_data)
        created = service.create_student(data)
        
        update_data = StudentUpdate(student_name="Updated Name")
        result = service.update_student(created.student_id, update_data)
        
        assert result is not None
        assert result.student_name == "Updated Name"
        assert result.email == sample_student_data["email"]
    
    def test_update_student_not_found(self, test_session):
        """Test updating a non-existent student returns None."""
        service = StudentService(test_session)
        update_data = StudentUpdate(student_name="Updated Name")
        
        result = service.update_student(999, update_data)
        
        assert result is None
    
    def test_update_student_duplicate_email(self, test_session, sample_student_data, another_student_data):
        """Test updating a student with duplicate email raises error."""
        service = StudentService(test_session)
        
        service.create_student(StudentCreate(**sample_student_data))
        created = service.create_student(StudentCreate(**another_student_data))
        
        update_data = StudentUpdate(email=sample_student_data["email"])
        
        with pytest.raises(ValueError, match="already registered"):
            service.update_student(created.student_id, update_data)
    
    def test_delete_student(self, test_session, sample_student_data):
        """Test deleting a student."""
        service = StudentService(test_session)
        data = StudentCreate(**sample_student_data)
        created = service.create_student(data)
        
        result = service.delete_student(created.student_id)
        
        assert result is True
        assert service.get_student(created.student_id) is None
    
    def test_delete_student_not_found(self, test_session):
        """Test deleting a non-existent student returns False."""
        service = StudentService(test_session)
        
        result = service.delete_student(999)
        
        assert result is False