"""
FastAPI application for the Evolution of Todo - Phase III (with Authentication)

This module sets up the main application with proper authentication configuration and routes.
"""
from fastapi import FastAPI
from .db import engine
from .models.task import Task
from .api.auth_api import router as auth_router
from .api.task_api import router as task_router
from sqlmodel import SQLModel


# Create the FastAPI application instance
app = FastAPI(
    title="Evolution of Todo - Phase III",
    description="A full-stack authenticated web application for task management",
    version="0.1.0"
)


# Include the authentication and task API routers
app.include_router(auth_router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(task_router, prefix="/api/v1/tasks", tags=["tasks"])


@app.on_event("startup")
def startup_event():
    """Initialize the database on application startup"""
    print("Initializing database...")
    SQLModel.metadata.create_all(bind=engine)


@app.get("/")
def read_root():
    """Root endpoint for the API"""
    return {"message": "Welcome to Evolution of Todo - Phase III API with Authentication"}


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "todo-api-auth"}