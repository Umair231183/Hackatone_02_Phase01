"""
Task service layer for the Evolution of Todo application

This module provides business logic for task operations.
"""
from typing import List, Optional
from sqlmodel import Session, select
from ..models.task import Task, TaskBase
from datetime import datetime


class TaskService:
    """Service class for handling task business logic"""
    
    @staticmethod
    def create_task(session: Session, task_data: TaskBase) -> Task:
        """
        Create a new task with the provided data.
        
        Args:
            session: Database session
            task_data: Task data to create
            
        Returns:
            Created Task instance
        """
        task = Task.from_orm(task_data)
        session.add(task)
        session.commit()
        session.refresh(task)
        return task
    
    @staticmethod
    def get_task_by_id(session: Session, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            session: Database session
            task_id: ID of the task to retrieve

        Returns:
            Task instance if found, None otherwise
        """
        statement = select(Task).where(Task.id == task_id)
        task = session.exec(statement).first()
        return task
    
    @staticmethod
    def get_all_tasks(session: Session) -> List[Task]:
        """
        Retrieve all tasks.
        
        Args:
            session: Database session
            
        Returns:
            List of all Task instances
        """
        statement = select(Task)
        tasks = session.exec(statement).all()
        return tasks
    
    @staticmethod
    def update_task(session: Session, task_id: int, task_data: TaskBase) -> Optional[Task]:
        """
        Update an existing task with new data.

        Args:
            session: Database session
            task_id: ID of the task to update
            task_data: New task data

        Returns:
            Updated Task instance if successful, None if task not found
        """
        task = TaskService.get_task_by_id(session, task_id)
        if not task:
            return None

        # Update task attributes
        task.title = task_data.title
        task.description = task_data.description
        task.updated_at = datetime.utcnow()

        if task_data.status != task.status:
            task.status = task_data.status
            task.updated_at = datetime.utcnow()

        session.add(task)
        session.commit()
        session.refresh(task)
        return task
    
    @staticmethod
    def delete_task(session: Session, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            session: Database session
            task_id: ID of the task to delete
            
        Returns:
            True if deletion was successful, False if task not found
        """
        task = TaskService.get_task_by_id(session, task_id)
        if not task:
            return False
        
        session.delete(task)
        session.commit()
        return True
    
    @staticmethod
    def mark_task_complete(session: Session, task_id: int) -> Optional[Task]:
        """
        Mark a task as complete.
        
        Args:
            session: Database session
            task_id: ID of the task to mark complete
            
        Returns:
            Updated Task instance if successful, None if task not found
        """
        task = TaskService.get_task_by_id(session, task_id)
        if not task:
            return None
        
        task.status = "complete"
        task.updated_at = datetime.utcnow()
        
        session.add(task)
        session.commit()
        session.refresh(task)
        return task
    
    @staticmethod
    def mark_task_incomplete(session: Session, task_id: int) -> Optional[Task]:
        """
        Mark a task as incomplete.
        
        Args:
            session: Database session
            task_id: ID of the task to mark incomplete
            
        Returns:
            Updated Task instance if successful, None if task not found
        """
        task = TaskService.get_task_by_id(session, task_id)
        if not task:
            return None
        
        task.status = "incomplete"
        task.updated_at = datetime.utcnow()
        
        session.add(task)
        session.commit()
        session.refresh(task)
        return task