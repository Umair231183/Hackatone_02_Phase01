"""
User entity model for the Evolution of Todo application with authentication

This module defines the User entity with all required authentication attributes as specified in the data model.
"""
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
import bcrypt


class UserBase(SQLModel):
    """Base class containing common fields for User creation and updates"""
    email: str = Field(regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    username: Optional[str] = Field(default=None, min_length=3, max_length=30, regex=r'^[a-zA-Z0-9_-]+$')


class User(UserBase, table=True):
    """User entity with all required authentication attributes for persistence in Neon DB"""
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str = Field(min_length=8)  # Store hashed password
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)


class UserRead(SQLModel):
    """Schema for returning user data without sensitive information"""
    id: int
    email: str
    username: Optional[str]
    created_at: datetime


class UserCreate(UserBase):
    """Schema for user creation with plain password (will be hashed on the server)"""
    password: str = Field(min_length=8)
    
    def hash_password(self):
        """Hash the password before storing"""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(self.password.encode('utf-8'), salt).decode('utf-8')


class UserUpdate(SQLModel):
    """Schema for user updates"""
    email: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = Field(default=None, min_length=8)