from pydantic import BaseModel, EmailStr

class StudentBase(BaseModel):
    student_name: str
    email: EmailStr
    course: str
    year: int
    mobile_number: str

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    student_name: str | None = None
    email: EmailStr | None = None
    course: str | None = None
    year: int | None = None
    mobile_number: str | None = None

class Student(StudentBase):
    student_id: int

    class Config:
        orm_mode = True