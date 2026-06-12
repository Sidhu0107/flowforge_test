"""SQLModel database models."""
from typing import Optional

from sqlmodel import Field, SQLModel


class Student(SQLModel, table=True):
    """Student database model."""

    __tablename__ = "students"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True, min_length=1, max_length=255)
    email: str = Field(index=True, unique=True, min_length=5, max_length=255)
    course: str = Field(min_length=1, max_length=255)
    year: int = Field(ge=1, le=8)
    mobile_number: str = Field(min_length=1, max_length=20)