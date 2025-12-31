"""
Task service for managing business logic
"""
from typing import List, Optional
from ..models.task import Task
from ..repositories.in_memory_task_repository import InMemoryTaskRepository
from ..exceptions.domain_errors import TaskNotFound, InvalidTaskData


class TaskService:
    """
    Service for managing task business logic
    """
    def __init__(self, repository: InMemoryTaskRepository):
        self.repository = repository

    def create_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Create a new task with validation
        """
        # Validate title is not empty or whitespace-only
        if not title or not title.strip():
            raise InvalidTaskData("Task title cannot be empty or whitespace-only")

        # Create task instance
        task = Task(
            id=0,  # Will be assigned by repository
            title=title.strip(),
            description=description,
            completed=False
        )

        # Save to repository
        return self.repository.create(task)

    def get_task(self, task_id: int) -> Task:
        """
        Retrieve a task by its ID
        """
        return self.repository.get_by_id(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks
        """
        return self.repository.get_all()

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        completed: Optional[bool] = None
    ) -> Task:
        """
        Update a task with validation
        """
        # Get existing task
        existing_task = self.repository.get_by_id(task_id)

        # Use existing values if not provided
        new_title = title.strip() if title is not None else existing_task.title
        new_description = description if description is not None else existing_task.description
        new_completed = completed if completed is not None else existing_task.completed

        # Validate title if it's being updated
        if title is not None and (not new_title or not new_title.strip()):
            raise InvalidTaskData("Task title cannot be empty or whitespace-only")

        # Create updated task
        updated_task = Task(
            id=task_id,
            title=new_title,
            description=new_description,
            completed=new_completed
        )

        # Save to repository
        return self.repository.update(task_id, updated_task)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID
        """
        return self.repository.delete(task_id)

    def toggle_task_completion(self, task_id: int) -> Task:
        """
        Toggle the completion status of a task
        """
        # Get existing task
        existing_task = self.repository.get_by_id(task_id)

        # Create updated task with toggled completion status
        updated_task = Task(
            id=existing_task.id,
            title=existing_task.title,
            description=existing_task.description,
            completed=not existing_task.completed
        )

        # Save to repository
        return self.repository.update(task_id, updated_task)