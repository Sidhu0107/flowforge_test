# Student API

This is a RESTful API for managing student records, built with FastAPI and SQLite.

## Installation

1. Clone the repository:
   
   git clone <repository-url>
   cd <repository-directory>
   

2. Create a virtual environment and activate it:
   
   python -m venv venv
   source venv/bin/activate  # On Windows use venv\Scripts\activate
   

3. Install the dependencies:
   
   pip install -r requirements.txt
   

## Running the Application

1. Set the DATABASE_URL environment variable if needed, default is sqlite:///./app.db.

2. Start the FastAPI server:
   
   uvicorn main:app --reload
   

3. The API will be available at http://127.0.0.1:8000.

## API Endpoints

- POST /students: Create a new student.
- GET /students/{student_id}: Retrieve a student by ID.
- GET /students: Retrieve all students.
- PUT /students/{student_id}: Update a student by ID.
- DELETE /students/{student_id}: Delete a student by ID.