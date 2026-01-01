"""
Task entity model for the Evolution of Todo application

This module defines the Task entity with all required attributes as specified in the data model.
"""
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional
from sqlalchemy.sql import func
from .user import User


class TaskBase(SQLModel):
    """Base class containing common fields for Task creation and updates"""
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default="", max_length=1000)
    status: str = Field(default="incomplete", regex="^(complete|incomplete)$")


class Task(TaskBase, table=True):
    """Task entity with all required attributes for persistence in Neon DB"""
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")  # Associate task with a user
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)