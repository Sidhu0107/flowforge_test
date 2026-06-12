# Student Management API

A FastAPI-based RESTful API for managing student records with CRUD operations. Built with SQLModel for ORM, Pydantic for validation, and SQLite for persistence.

## Features

- Create, read, update, and delete student records
- Consistent JSON response envelope
- Comprehensive validation with meaningful error messages
- Auto-generated SQLite database on startup
- Health check endpoint
- Unit and integration tests

## Tech Stack

- **FastAPI 0.115** - Modern Python web framework
- **Uvicorn 0.22** - ASGI server
- **SQLModel 0.0.8** - ORM built on SQLAlchemy 2.0
- **Pydantic 2.7** - Data validation
- **SQLite 3.45** - Local database

## Installation

### Prerequisites

- Python 3.10 or higher
- pip or uv

### Using pip

```bash
pip install -r requirements.txt
```

### Using uv

```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv sync
```

## Running the Application

### Development Mode

```bash
uvicorn app.main:app --reload
```

Or using Python directly:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Environment Variables

- `DATABASE_URL` - Database connection string (default: `sqlite:///./students.db`)
- `PORT` - Server port (default: `8000`)

## API Documentation

Once running, visit the interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/students` | Create a new student |
| GET | `/students` | List all students |
| GET | `/students/{id}` | Get a specific student |
| PUT | `/students/{id}` | Update a student |
| DELETE | `/students/{id}` | Delete a student |
| GET | `/health` | Health check |

### Student Schema

```json
{
  "name": "string (required)",
  "email": "string (email format, required)",
  "course": "string (required)",
  "year": "integer (1-8, required)",
  "mobile_number": "string (required)"
}
```

### Response Format

All responses follow a consistent envelope format:

```json
{
  "data": { ... },
  "error": null
}
```

### Error Codes

- `STUDENT_NOT_FOUND` - Student with given ID does not exist
- `EMAIL_ALREADY_EXISTS` - Email address is already in use
- `INVALID_YEAR` - Year must be between 1 and 8
- `VALIDATION_ERROR` - Request data validation failed
- `INTERNAL_ERROR` - Unexpected server error

## Testing

### Install Test Dependencies

```bash
pip install pytest pytest-asyncio httpx
```

Or with uv:

```bash
uv add --dev pytest pytest-asyncio httpx
```

### Run All Tests

```bash
pytest
```

### Run Tests with Coverage

```bash
pytest --cov=app tests/
```

### Test Categories

- `tests/test_models.py` - Unit tests for data models
- `tests/test_crud.py` - Unit tests for CRUD operations
- `tests/test_api.py` - Integration tests for API endpoints

## Project Structure

```
flowforge_test/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application entry point
│   ├── database.py     # Database configuration
│   ├── models.py       # SQLModel database models
│   ├── schemas.py      # Pydantic request/response schemas
│   ├── crud.py         # CRUD operations
│   ├── routes.py       # API endpoints
│   └── errors.py       # Custom exceptions and error codes
├── tests/
│   ├── __init__.py
│   ├── conftest.py     # Test fixtures
│   ├── test_models.py  # Model unit tests
│   ├── test_crud.py    # CRUD unit tests
│   └── test_api.py     # API integration tests
├── requirements.txt
├── pyproject.toml
└── README.md
```

## License

MIT License