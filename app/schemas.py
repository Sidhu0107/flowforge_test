"""Pydantic schemas for request/response validation."""
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
import re


class StudentCreate(BaseModel):
    """Schema for creating a new student."""
    
    student_name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr = Field(..., max_length=255)
    course: str = Field(..., min_length=1, max_length=100)
    year: int = Field(..., ge=1, le=6)
    mobile_number: str = Field(..., max_length=15)
    
    @field_validator("mobile_number")
    @classmethod
    def validate_mobile_number(cls, v: str) -> str:
        """Validate mobile number is in E.164 format."""
        pattern = r"^\+?[1-9]\d{1,14}$"
        if not re.match(pattern, v):
            raise ValueError("Mobile number must be in E.164 format (e.g., +1234567890)")
        return v


class StudentUpdate(BaseModel):
    """Schema for updating an existing student."""
    
    student_name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = Field(None, max_length=255)
    course: Optional[str] = Field(None, min_length=1, max_length=100)
    year: Optional[int] = Field(None, ge=1, le=6)
    mobile_number: Optional[str] = Field(None, max_length=15)
    
    @field_validator("mobile_number")
    @classmethod
    def validate_mobile_number(cls, v: Optional[str]) -> Optional[str]:
        """Validate mobile number is in E.164 format if provided."""
        if v is not None:
            pattern = r"^\+?[1-9]\d{1,14}$"
            if not re.match(pattern, v):
                raise ValueError("Mobile number must be in E.164 format (e.g., +1234567890)")
        return v


class StudentResponse(BaseModel):
    """Schema for student response."""
    
    student_id: int
    student_name: str
    email: str
    course: str
    year: int
    mobile_number: str
    
    model_config = {"from_attributes": True}


class StudentListResponse(BaseModel):
    """Schema for list of students response."""
    
    students: list[StudentResponse]