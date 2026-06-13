"""Integration tests for the student API endpoints."""
import pytest
from fastapi import status


class TestCreateStudent:
    """Tests for POST /students endpoint."""
    
    def test_create_student_success(self, client, sample_student_data):
        """Test creating a student successfully."""
        response = client.post("/students", json=sample_student_data)
        
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["student_id"] is not None
        assert data["student_name"] == sample_student_data["student_name"]
        assert data["email"] == sample_student_data["email"]
        assert data["course"] == sample_student_data["course"]
        assert data["year"] == sample_student_data["year"]
        assert data["mobile_number"] == sample_student_data["mobile_number"]
    
    def test_create_student_duplicate_email(self, client, sample_student_data):
        """Test creating a student with duplicate email returns error."""
        client.post("/students", json=sample_student_data)
        response = client.post("/students", json=sample_student_data)
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert "already registered" in response.json()["detail"]
    
    def test_create_student_invalid_email(self, client, sample_student_data):
        """Test creating a student with invalid email returns error."""
        sample_student_data["email"] = "invalid-email"
        response = client.post("/students", json=sample_student_data)
        
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    
    def test_create_student_invalid_year(self, client, sample_student_data):
        """Test creating a student with invalid year returns error."""
        sample_student_data["year"] = 7
        response = client.post("/students", json=sample_student_data)
        
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    
    def test_create_student_invalid_mobile(self, client, sample_student_data):
        """Test creating a student with invalid mobile number returns error."""
        sample_student_data["mobile_number"] = "invalid"
        response = client.post("/students", json=sample_student_data)
        
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
    
    def test_create_student_missing_required_field(self, client, sample_student_data):
        """Test creating a student without required field returns error."""
        del sample_student_data["email"]
        response = client.post("/students", json=sample_student_data)
        
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


class TestGetStudent:
    """Tests for GET /students/{student_id} endpoint."""
    
    def test_get_student_success(self, client, sample_student_data):
        """Test getting a student successfully."""
        create_response = client.post("/students", json=sample_student_data)
        student_id = create_response.json()["student_id"]
        
        response = client.get(f"/students/{student_id}")
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["student_id"] == student_id
        assert data["email"] == sample_student_data["email"]
    
    def test_get_student_not_found(self, client):
        """Test getting a non-existent student returns 404."""
        response = client.get("/students/999")
        
        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert "not found" in response.json()["detail"]


class TestGetAllStudents:
    """Tests for GET /students endpoint."""
    
    def test_get_all_students_empty(self, client):
        """Test getting all students when none exist."""
        response = client.get("/students")
        
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["students"] == []
    
    def test_get_all_students(self, client, sample_student_data, another_student_data):
        """Test getting all students."""
        client.post("/students", json=sample_student_data)
        client.post("/students", json=another_student_data)
        
        response = client.get("/students")
        
        assert response.status_code == status.HTTP_200_OK
        students = response.json()["students"]
        assert len(students) == 2


class TestUpdateStudent:
    """Tests for PUT /students/{student_id} endpoint."""
    
    def test_update_student_success(self, client, sample_student_data):
        """Test updating a student successfully."""
        create_response = client.post("/students", json=sample_student_data)
        student_id = create_response.json()["student_id"]
        
        update_data = {"student_name": "Updated Name"}
        response = client.put(f"/students/{student_id}", json=update_data)
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["student_name"] == "Updated Name"
        assert data["email"] == sample_student_data["email"]
    
    def test_update_student_not_found(self, client):
        """Test updating a non-existent student returns 404."""
        response = client.put("/students/999", json={"student_name": "Updated"})
        
        assert response.status_code == status.HTTP_404_NOT_FOUND
    
    def test_update_student_duplicate_email(self, client, sample_student_data, another_student_data):
        """Test updating a student with duplicate email returns error."""
        client.post("/students", json=sample_student_data)
        create_response = client.post("/students", json=another_student_data)
        student_id = create_response.json()["student_id"]
        
        update_data = {"email": sample_student_data["email"]}
        response = client.put(f"/students/{student_id}", json=update_data)
        
        assert response.status_code == status.HTTP_400_BAD_REQUEST
    
    def test_update_student_partial(self, client, sample_student_data):
        """Test partial update of a student."""
        create_response = client.post("/students", json=sample_student_data)
        student_id = create_response.json()["student_id"]
        
        update_data = {"year": 4}
        response = client.put(f"/students/{student_id}", json=update_data)
        
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["year"] == 4
        assert data["student_name"] == sample_student_data["student_name"]


class TestDeleteStudent:
    """Tests for DELETE /students/{student_id} endpoint."""
    
    def test_delete_student_success(self, client, sample_student_data):
        """Test deleting a student successfully."""
        create_response = client.post("/students", json=sample_student_data)
        student_id = create_response.json()["student_id"]
        
        response = client.delete(f"/students/{student_id}")
        
        assert response.status_code == status.HTTP_204_NO_CONTENT
        
        get_response = client.get(f"/students/{student_id}")
        assert get_response.status_code == status.HTTP_404_NOT_FOUND
    
    def test_delete_student_not_found(self, client):
        """Test deleting a non-existent student returns 404."""
        response = client.delete("/students/999")
        
        assert response.status_code == status.HTTP_404_NOT_FOUND


class TestHealthCheck:
    """Tests for health check endpoint."""
    
    def test_health_check(self, client):
        """Test health check endpoint."""
        response = client.get("/health")
        
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["status"] == "healthy"