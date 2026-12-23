from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

# import email validation


class UserCreate(BaseModel):
    username: str = Field(..., description="The username of the user", max_length=50)
    email : EmailStr = Field(..., description="The email of the user")
    phone: str = Field(..., description="The phone number of the user", max_length=20)
    password: str = Field(..., description="The password of the user", min_length=8)    


class UserResponse(BaseModel):
    id: int = Field(..., description="The ID of the user")
    username: str = Field(..., description="The username of the user", max_length=50)
    email : EmailStr = Field(..., description="The email of the user")
    phone: str = Field(..., description="The phone number of the user", max_length=20)
    created_at: datetime  
    class Config:
        orm_mode = True