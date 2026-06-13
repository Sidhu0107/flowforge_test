# yex - Student Management REST API

yex is a production-ready REST API built with FastAPI for managing student records. It provides complete CRUD (Create, Read, Update, Delete) operations for student data with validation, error handling, and persistent storage in SQLite.

## Features

- **CRUD Operations**: Full support for creating, reading, updating, and deleting student records
- **Data Validation**: Pydantic-based validation with email format checking, E.164 mobile number format, and range constraints
- **Database**: SQLite with SQLAlchemy ORM for reliable data persistence
- **Auto-migration**: Automatic table creation on application startup
- **Alembic Migrations**: Version-controlled database schema migrations
- **Health Check**: Endpoint for monitoring service health
- **Logging**: Comprehensive logging for key operations

## Tech Stack

- **FastAPI 0.115**: Modern Python web framework
- **Uvicorn 0.23**: ASGI server
- **SQLAlchemy 2.0**: ORM for database operations
- **Pydantic 2.9**: Data validation
- **Alembic 1.12**: Database migrations
- **SQLite 3.41**: Database engine

## Installation

### Prerequisites

- Python 3.11 or higher
- pip or uv package manager

### Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd flowforge_test
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Start the server

```bash
python -m app.main
```

Or with uvicorn directly:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

The server will start on `http://localhost:8000`.

### API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Create Student
```
POST /students
```

Creates a new student record.

**Request Body:**
```json
{
  "student_name": "John Doe",
  "email": "john.doe@example.com",
  "course": "Computer Science",
  "year": 2,
  "mobile_number": "+1234567890"
}
```

**Response:** `201 Created`
```json
{
  "student_id": 1,
  "student_name": "John Doe",
  "email": "john.doe@example.com",
  "course": "Computer Science",
  "year": 2,
  "mobile_number": "+1234567890"
}
```

### Get Student by ID
```
GET /students/{student_id}
```

**Response:** `200 OK` with student object or `404 Not Found`

### Get All Students
```
GET /students
```

**Response:** `200 OK`
```json
{
  "students": [...]
}
```

### Update Student
```
PUT /students/{student_id}
```

**Request Body:** Partial or full student object

**Response:** `200 OK` with updated student or `404 Not Found`

### Delete Student
```
DELETE /students/{student_id}
```

**Response:** `204 No Content` or `404 Not Found`

### Health Check
```
GET /health
```

**Response:** `200 OK`
```json
{
  "status": "healthy",
  "service": "yex"
}
```

## Validation Rules

| Field | Rules |
|-------|-------|
| student_name | 1-100 characters, required |
| email | Valid email format, max 255 chars, unique |
| course | 1-100 characters, required |
| year | Integer 1-6, required |
| mobile_number | E.164 format (e.g., +1234567890), max 15 chars |

## Running Tests

Execute the test suite:

```bash
pytest -v
```

Run with coverage:

```bash
pytest --cov=app tests/
```

## Database Migrations

The application automatically creates the database tables on startup. For manual migrations:

```bash
# Create a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

## Configuration

Environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| DATABASE_URL | `sqlite:///students.db` | Database connection string |
| LOG_LEVEL | `INFO` | Logging level (DEBUG, INFO, WARNING, ERROR) |

## Project Structure

```
flowforge_test/
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       └── 001_create_students.py
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── repository.py
│   ├── routes.py
│   ├── schemas.py
│   └── service.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_api.py
│   └── test_service.py
├── alembic.ini
├── pyproject.toml
├── README.md
└── requirements.txt
```

## Error Handling

The API returns appropriate HTTP status codes:

- `201 Created`: Student created successfully
- `200 OK`: Request successful
- `204 No Content`: Delete successful
- `400 Bad Request`: Validation error (e.g., duplicate email)
- `404 Not Found`: Resource not found
- `422 Unprocessable Entity`: Request validation failed

## License

MIT License