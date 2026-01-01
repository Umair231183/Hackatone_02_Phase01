"""
Database setup for the Evolution of Todo application

This module configures the database connection using SQLModel and Neon DB.
"""
from sqlmodel import create_engine, Session
from typing import Generator
import os

# Get database URL from environment variable or use a default
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create the database engine
engine = create_engine(DATABASE_URL, echo=False)


def get_session() -> Generator[Session, None, None]:
    """Provide a database session for dependency injection"""
    with Session(engine) as session:
        yield session