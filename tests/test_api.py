"""Integration tests for Student API endpoints."""
import pytest
from fastapi.testclient import TestClient


class TestHealthCheck:
    """Tests for health check endpoint."""

    def test_health_check(self, client: TestClient):
        """Test health check returns healthy status."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}


class TestCreateStudentEndpoint:
    """Tests for POST /students endpoint."""

    def test_create_student_success(self, client: TestClient, sample_student_data):
        """Test successful student creation."""
        response = client.post("/students", json=sample_student_data)

        assert response.status_code == 201
        data = response.json()
        assert data["data"] is not None
        assert data["error"] is None
        assert data["data"]["name"] == sample_student_data["name"]
        assert data["data"]["email"] == sample_student_data["email"]
        assert data["data"]["course"] == sample_student_data["course"]
        assert data["data"]["year"] == sample_student_data["year"]
        assert data["data"]["mobile_number"] == sample_student_data["mobile_number"]
        assert "id" in data["data"]

    def test_create_student_invalid_email(self, client: TestClient):
        """Test student creation with invalid email."""
        response = client.post(
            "/students",
            json={
                "name": "John Doe",
                "email": "invalid-email",
                "course": "Computer Science",
                "year": 1,
                "mobile_number": "1234567890",
            },
        )

        assert response.status_code == 400
        data = response.json()
        assert data["error"] == "VALIDATION_ERROR"

    def test_create_student_invalid_year(self, client: TestClient, sample_student_data):
        """Test student creation with invalid year."""
        sample_student_data["year"] = 15
        response = client.post("/students", json=sample_student_data)

        assert response.status_code == 400
        data = response.json()
        assert data["error"] == "VALIDATION_ERROR"

    def test_create_student_duplicate_email(
        self, client: TestClient, sample_student_data
    ):
        """Test student creation with duplicate email."""
        client.post("/students", json=sample_student_data)

        sample_student_data["name"] = "Jane Doe"
        response = client.post("/students", json=sample_student_data)

        assert response.status_code == 409
        data = response.json()
        assert data["detail"]["error"] == "EMAIL_ALREADY_EXISTS"


class TestGetStudentEndpoint:
    """Tests for GET /students/{id} endpoint."""

    def test_get_student_success(self, client: TestClient, sample_student_data):
        """Test successful student retrieval."""
        create_response = client.post("/students", json=sample_student_data)
        student_id = create_response.json()["data"]["id"]

        response = client.get(f"/students/{student_id}")

        assert response.status_code == 200
        data = response.json()
        assert data["data"] is not None
        assert data["error"] is None
        assert data["data"]["id"] == student_id
        assert data["data"]["email"] == sample_student_data["email"]

    def test_get_student_not_found(self, client: TestClient):
        """Test getting non-existent student."""
        response = client.get("/students/9999")

        assert response.status_code == 404
        data = response.json()
        assert data["detail"]["error"] == "STUDENT_NOT_FOUND"


class TestListStudentsEndpoint:
    """Tests for GET /students endpoint."""

    def test_list_students_empty(self, client: TestClient):
        """Test listing students when database is empty."""
        response = client.get("/students")

        assert response.status_code == 200
        data = response.json()
        assert data["data"] == []
        assert data["error"] is None

    def test_list_students_multiple(
        self, client: TestClient, sample_student_data, sample_student_data_2
    ):
        """Test listing multiple students."""
        client.post("/students", json=sample_student_data)
        client.post("/students", json=sample_student_data_2)

        response = client.get("/students")

        assert response.status_code == 200
        data = response.json()
        assert len(data["data"]) == 2
        assert data["error"] is None


class TestUpdateStudentEndpoint:
    """Tests for PUT /students/{id} endpoint."""

    def test_update_student_success(self, client: TestClient, sample_student_data):
        """Test successful student update."""
        create_response = client.post("/students", json=sample_student_data)
        student_id = create_response.json()["data"]["id"]

        update_data = {"name": "Updated Name", "year": 3}
        response = client.put(f"/students/{student_id}", json=update_data)

        assert response.status_code == 200
        data = response.json()
        assert data["data"]["name"] == "Updated Name"
        assert data["data"]["year"] == 3
        assert data["data"]["email"] == sample_student_data["email"]

    def test_update_student_not_found(self, client: TestClient):
        """Test updating non-existent student."""
        response = client.put("/students/9999", json={"name": "New Name"})

        assert response.status_code == 404
        data = response.json()
        assert data["detail"]["error"] == "STUDENT_NOT_FOUND"

    def test_update_student_duplicate_email(
        self, client: TestClient, sample_student_data, sample_student_data_2
    ):
        """Test updating student with duplicate email."""
        client.post("/students", json=sample_student_data)
        create_response = client.post("/students", json=sample_student_data_2)
        student_id = create_response.json()["data"]["id"]

        update_data = {"email": sample_student_data["email"]}
        response = client.put(f"/students/{student_id}", json=update_data)

        assert response.status_code == 409
        data = response.json()
        assert data["detail"]["error"] == "EMAIL_ALREADY_EXISTS"

    def test_update_student_invalid_year(
        self, client: TestClient, sample_student_data
    ):
        """Test updating student with invalid year."""
        create_response = client.post("/students", json=sample_student_data)
        student_id = create_response.json()["data"]["id"]

        update_data = {"year": 15}
        response = client.put(f"/students/{student_id}", json=update_data)

        assert response.status_code == 400


class TestDeleteStudentEndpoint:
    """Tests for DELETE /students/{id} endpoint."""

    def test_delete_student_success(self, client: TestClient, sample_student_data):
        """Test successful student deletion."""
        create_response = client.post("/students", json=sample_student_data)
        student_id = create_response.json()["data"]["id"]

        response = client.delete(f"/students/{student_id}")

        assert response.status_code == 200
        data = response.json()
        assert data["data"] is None
        assert data["error"] is None

        get_response = client.get(f"/students/{student_id}")
        assert get_response.status_code == 404

    def test_delete_student_not_found(self, client: TestClient):
        """Test deleting non-existent student."""
        response = client.delete("/students/9999")

        assert response.status_code == 404
        data = response.json()
        assert data["detail"]["error"] == "STUDENT_NOT_FOUND"


class TestGlobalErrorHandling:
    """Tests for global error handling."""

    def test_validation_error_response_format(self, client: TestClient):
        """Test that validation errors return consistent response format."""
        response = client.post(
            "/students",
            json={
                "name": "",
                "email": "invalid",
                "course": "",
                "year": 0,
                "mobile_number": "",
            },
        )

        assert response.status_code == 400
        data = response.json()
        assert "error" in data
        assert data["error"] == "VALIDATION_ERROR"
        assert "details" in data

    def test_not_found_error_response_format(self, client: TestClient):
        """Test that not found errors return consistent response format."""
        response = client.get("/students/9999")

        assert response.status_code == 404
        data = response.json()
        assert "detail" in data
        assert data["detail"]["error"] == "STUDENT_NOT_FOUND"