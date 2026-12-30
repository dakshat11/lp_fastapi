from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from models.users import CourseCategory

class UserLogin(BaseModel):
    email : EmailStr = Field(..., description="Enter your registered email")
    password: str = Field(..., description="Enter you password")

class UserCreate(BaseModel):
    username: str = Field(..., description="The username of the user", max_length=50)
    email: EmailStr = Field(..., description="The email of the user")
    phone: str = Field(..., description="The phone number of the user", max_length=20)
    password: str = Field(..., description="The password of the user", min_length=8)


class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, description="The username of the user", max_length=50)
    email: Optional[EmailStr] = Field(None, description="The email of the user")
    phone: Optional[str] = Field(None, description="The phone number of the user", max_length=20)
    password: Optional[str] = Field(None, description="The password of the user", min_length=8)


class UserResponse(BaseModel):
    id: int = Field(..., description="The ID of the user")
    username: str = Field(..., description="The username of the user", max_length=50)
    email: EmailStr = Field(..., description="The email of the user")
    phone: str = Field(..., description="The phone number of the user", max_length=20)
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CourseCreate(BaseModel):
    name: str = Field(..., description="Name of the course", max_length=50)
    category: CourseCategory = Field(..., description="Category of the course")
    duration: int = Field(..., description="Duration of the course in hours", gt=0, lt=121)


class CourseUpdate(BaseModel):
    name: Optional[str] = Field(None, description="Name of the course", max_length=50)
    category: Optional[CourseCategory] = Field(None, description="Category of the course")
    duration: Optional[int] = Field(None, description="Duration of the course in hours", gt=0, lt=121)


class CourseResponse(BaseModel):
    id: int = Field(..., description="The ID of the course")
    name: str = Field(..., description="Name of the course", max_length=50)
    category: CourseCategory = Field(..., description="Category of the course")
    duration: int = Field(..., description="Duration of the course in hours", gt=0, lt=121)

    model_config = ConfigDict(from_attributes=True)


class MessageResponse(BaseModel):
    message: str




