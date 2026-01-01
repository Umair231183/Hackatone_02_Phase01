"""
API endpoints for task operations in the Evolution of Todo application

This module defines all the API endpoints for CRUD operations on tasks.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import List, Optional
from datetime import datetime
from ..db import get_session
from ..models.task import Task, TaskBase
from ..models.user import User
from ..api.auth_api import oauth2_scheme, SECRET_KEY, ALGORITHM, get_current_user
from jose import JWTError, jwt

# Create the API router
router = APIRouter(prefix="/api/v1/tasks", tags=["tasks"])


@router.post("/tasks", status_code=201)
def create_task(
    task_data: TaskBase,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create a new task with the provided title and optional description.

    Args:
        task_data: Task data including title and optional description
        current_user: The authenticated user creating the task
        session: Database session dependency

    Returns:
        Created Task object with assigned ID and default status
    """
    try:
        # Validate that title is not empty
        if not task_data.title or len(task_data.title.strip()) == 0:
            raise HTTPException(status_code=400, detail="Task title cannot be empty")

        # Create a new task instance associated with the current user
        task = Task(
            title=task_data.title,
            description=task_data.description,
            status=task_data.status,
            user_id=current_user.id  # Associate task with the current user
        )

        # Add to session and commit
        session.add(task)
        session.commit()
        session.refresh(task)

        # Return success response with the created task
        return {
            "success": True,
            "data": {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "status": task.status,
                "user_id": task.user_id,
                "created_at": task.created_at,
                "updated_at": task.updated_at
            },
            "message": "Task created successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while creating the task: {str(e)}")


@router.get("/tasks")
def read_tasks(
    status: Optional[str] = None,
    limit: int = 100,
    offset: int = 0,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Retrieve all tasks with their details for the current user.

    Args:
        status: Optional filter for task status ("complete", "incomplete", or "all")
        limit: Maximum number of tasks to return (default: 100)
        offset: Number of tasks to skip (default: 0)
        current_user: The authenticated user whose tasks to retrieve
        session: Database session dependency

    Returns:
        List of all Task objects for the current user
    """
    try:
        # Build query based on status filter and user association
        query = select(Task).where(Task.user_id == current_user.id)

        if status and status.lower() != "all":
            if status.lower() in ["complete", "incomplete"]:
                query = query.where(Task.status == status.lower())
            else:
                raise HTTPException(status_code=400, detail="Status must be 'complete', 'incomplete', or 'all'")

        # Apply limit and offset
        query = query.offset(offset).limit(limit)

        tasks = session.exec(query).all()

        return {
            "success": True,
            "data": {
                "tasks": [
                    {
                        "id": task.id,
                        "title": task.title,
                        "description": task.description,
                        "status": task.status,
                        "user_id": task.user_id,
                        "created_at": task.created_at,
                        "updated_at": task.updated_at
                    } for task in tasks
                ],
                "total": len(tasks)
            },
            "message": "Tasks retrieved successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while retrieving tasks: {str(e)}")


@router.get("/tasks/{task_id}")
def read_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Retrieve a specific task by its ID for the current user.

    Args:
        task_id: ID of the task to retrieve
        current_user: The authenticated user requesting the task
        session: Database session dependency

    Returns:
        Task object if found

    Raises:
        HTTPException: If task with specified ID is not found or doesn't belong to the user
    """
    try:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found")

        # Check if the task belongs to the current user
        if task.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Access denied: Task does not belong to the current user")

        return {
            "success": True,
            "data": {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "status": task.status,
                "user_id": task.user_id,
                "created_at": task.created_at,
                "updated_at": task.updated_at
            },
            "message": "Task retrieved successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while retrieving the task: {str(e)}")


@router.put("/tasks/{task_id}")
def update_task(
    task_id: int,
    task_data: TaskBase,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Update an existing task's details for the current user.

    Args:
        task_id: ID of the task to update
        task_data: New task data to update with
        current_user: The authenticated user updating the task
        session: Database session dependency

    Returns:
        Updated Task object

    Raises:
        HTTPException: If task with specified ID is not found or doesn't belong to the user
    """
    try:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found")

        # Check if the task belongs to the current user
        if task.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Access denied: Task does not belong to the current user")

        # Update task attributes if provided in task_data
        if task_data.title is not None:
            if not task_data.title or len(task_data.title.strip()) == 0:
                raise HTTPException(status_code=400, detail="Task title cannot be empty")
            task.title = task_data.title

        if task_data.description is not None:
            task.description = task_data.description

        if task_data.status is not None:
            if task_data.status not in ["complete", "incomplete"]:
                raise HTTPException(status_code=400, detail="Status must be either 'complete' or 'incomplete'")
            task.status = task_data.status

        task.updated_at = datetime.now()
        session.add(task)
        session.commit()
        session.refresh(task)

        return {
            "success": True,
            "data": {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "status": task.status,
                "user_id": task.user_id,
                "created_at": task.created_at,
                "updated_at": task.updated_at
            },
            "message": "Task updated successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while updating the task: {str(e)}")


@router.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Delete a task by its ID for the current user.

    Args:
        task_id: ID of the task to delete
        current_user: The authenticated user deleting the task
        session: Database session dependency

    Returns:
        Confirmation message

    Raises:
        HTTPException: If task with specified ID is not found or doesn't belong to the user
    """
    try:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found")

        # Check if the task belongs to the current user
        if task.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Access denied: Task does not belong to the current user")

        session.delete(task)
        session.commit()

        return {
            "success": True,
            "data": {
                "deleted_id": task_id
            },
            "message": "Task deleted successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while deleting the task: {str(e)}")


@router.patch("/tasks/{task_id}/complete")
def mark_task_complete(
    task_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Mark a task as complete for the current user.

    Args:
        task_id: ID of the task to mark complete
        current_user: The authenticated user marking the task complete
        session: Database session dependency

    Returns:
        Updated Task object with status changed to "complete"

    Raises:
        HTTPException: If task with specified ID is not found or doesn't belong to the user
    """
    try:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found")

        # Check if the task belongs to the current user
        if task.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Access denied: Task does not belong to the current user")

        task.status = "complete"
        task.updated_at = datetime.now()
        session.add(task)
        session.commit()
        session.refresh(task)

        return {
            "success": True,
            "data": {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "status": task.status,
                "user_id": task.user_id,
                "created_at": task.created_at,
                "updated_at": task.updated_at
            },
            "message": "Task marked as complete"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while marking the task as complete: {str(e)}")


@router.patch("/tasks/{task_id}/incomplete")
def mark_task_incomplete(
    task_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Mark a task as incomplete for the current user.

    Args:
        task_id: ID of the task to mark incomplete
        current_user: The authenticated user marking the task incomplete
        session: Database session dependency

    Returns:
        Updated Task object with status changed to "incomplete"

    Raises:
        HTTPException: If task with specified ID is not found or doesn't belong to the user
    """
    try:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found")

        # Check if the task belongs to the current user
        if task.user_id != current_user.id:
            raise HTTPException(status_code=403, detail="Access denied: Task does not belong to the current user")

        task.status = "incomplete"
        task.updated_at = datetime.now()
        session.add(task)
        session.commit()
        session.refresh(task)

        return {
            "success": True,
            "data": {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "status": task.status,
                "user_id": task.user_id,
                "created_at": task.created_at,
                "updated_at": task.updated_at
            },
            "message": "Task marked as incomplete"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while marking the task as incomplete: {str(e)}")