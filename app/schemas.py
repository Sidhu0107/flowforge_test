"""Pydantic schemas for request/response validation."""
from typing import Any, Generic, Optional, TypeVar

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class StudentBase(BaseModel):
    """Base schema for student data."""

    name: str = Field(min_length=1, max_length=255, description="Student's full name")
    email: EmailStr = Field(max_length=255, description="Student's email address")
    course: str = Field(min_length=1, max_length=255, description="Course name")
    year: int = Field(ge=1, le=8, description="Academic year (1-8)")
    mobile_number: str = Field(min_length=1, max_length=20, description="Mobile number")


class StudentCreate(StudentBase):
    """Schema for creating a new student."""

    pass


class StudentUpdate(BaseModel):
    """Schema for updating an existing student. All fields are optional."""

    name: Optional[str] = Field(default=None, min_length=1, max_length=255)
    email: Optional[EmailStr] = Field(default=None, max_length=255)
    course: Optional[str] = Field(default=None, min_length=1, max_length=255)
    year: Optional[int] = Field(default=None, ge=1, le=8)
    mobile_number: Optional[str] = Field(default=None, min_length=1, max_length=20)


class StudentResponse(StudentBase):
    """Schema for student response data."""

    model_config = ConfigDict(from_attributes=True)

    id: int


T = TypeVar("T")


class APIResponse(BaseModel, Generic[T]):
    """Generic API response envelope."""

    data: Optional[T] = None
    error: Optional[str] = None


class StudentListResponse(APIResponse):
    """API response for list of students."""

    data: list[StudentResponse] = Field(default_factory=list)


class ErrorResponse(APIResponse):
    """API response for error cases."""

    data: None = None
    error: str