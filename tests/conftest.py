"""Test fixtures and configuration."""
import os
import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool

from app.database import get_session
from app.main import app


@pytest.fixture(scope="function")
def test_engine():
    """Create a test database engine with in-memory SQLite."""
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    return engine


@pytest.fixture(scope="function")
def test_session(test_engine):
    """Create a test database session."""
    with Session(test_engine) as session:
        yield session


@pytest.fixture(scope="function")
def client(test_engine):
    """Create a test client with test database."""

    def get_test_session():
        with Session(test_engine) as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def sample_student_data():
    """Sample student data for testing."""
    return {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "course": "Computer Science",
        "year": 1,
        "mobile_number": "1234567890",
    }


@pytest.fixture
def sample_student_data_2():
    """Second sample student data for testing."""
    return {
        "name": "Jane Smith",
        "email": "jane.smith@example.com",
        "course": "Mathematics",
        "year": 2,
        "mobile_number": "0987654321",
    }