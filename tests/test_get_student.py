"""Tests for GET /students/{id} endpoint."""
import pytest
from fastapi.testclient import TestClient

from app.main import app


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
