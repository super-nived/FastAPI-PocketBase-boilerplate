"""User schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    email: EmailStr = Field(description="User email address")
    name: Optional[str] = Field(default=None, description="User display name")


class UserCreate(UserBase):
    password: str = Field(min_length=8, description="Password")


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    name: Optional[str] = None
    password: Optional[str] = Field(default=None, min_length=8)


class UserResponse(UserBase):
    id: str
    is_active: bool = True
    created: Optional[datetime] = None
    updated: Optional[datetime] = None

    class Config:
        from_attributes = True

