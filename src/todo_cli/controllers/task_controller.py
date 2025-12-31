"""
Task controller for the Todo Console Application
"""
from typing import Optional
from ...todo_domain.services.task_service import TaskService
from ...todo_domain.models.task import Task
from ...todo_domain.exceptions.domain_errors import TaskNotFound, InvalidTaskData


class TaskController:
    """
    Controller that interfaces between CLI and domain layer for task operations
    """

    def __init__(self, task_service: TaskService):
        self.task_service = task_service

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task through the domain service
        """
        return self.task_service.create_task(title, description)

    def view_tasks(self) -> list:
        """
        Retrieve all tasks from the domain service
        """
        return self.task_service.get_all_tasks()

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        completed: Optional[bool] = None
    ) -> Task:
        """
        Update a task through the domain service
        """
        return self.task_service.update_task(task_id, title, description, completed)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task through the domain service
        """
        return self.task_service.delete_task(task_id)

    def toggle_task_completion(self, task_id: int) -> Task:
        """
        Toggle task completion status through the domain service
        """
        return self.task_service.toggle_task_completion(task_id)

    def get_task(self, task_id: int) -> Task:
        """
        Get a specific task through the domain service
        """
        return self.task_service.get_task(task_id)