"""
In-memory repository for managing tasks
"""
from typing import List, Optional
from ..models.task import Task
from ..exceptions.domain_errors import TaskNotFound


class InMemoryTaskRepository:
    """
    Repository for managing tasks in memory only
    """
    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id = 1
        self._highest_id_ever = 0

    def create(self, task: Task) -> Task:
        """
        Create a new task with an auto-generated ID
        """
        # Assign the next available ID
        task.id = self._next_id
        self._tasks[task.id] = task

        # Update the highest ID ever assigned to ensure IDs are never reused after deletion
        if task.id > self._highest_id_ever:
            self._highest_id_ever = task.id
        self._next_id = self._highest_id_ever + 1

        return task

    def get_by_id(self, task_id: int) -> Task:
        """
        Retrieve a task by its ID
        """
        if task_id not in self._tasks:
            raise TaskNotFound(task_id)
        return self._tasks[task_id]

    def get_all(self) -> List[Task]:
        """
        Retrieve all tasks
        """
        return list(self._tasks.values())

    def update(self, task_id: int, updated_task: Task) -> Task:
        """
        Update an existing task
        """
        if task_id not in self._tasks:
            raise TaskNotFound(task_id)

        # Maintain the original ID
        updated_task.id = task_id
        self._tasks[task_id] = updated_task
        return updated_task

    def delete(self, task_id: int) -> bool:
        """
        Delete a task by its ID
        """
        if task_id not in self._tasks:
            raise TaskNotFound(task_id)

        del self._tasks[task_id]
        return True

    def exists(self, task_id: int) -> bool:
        """
        Check if a task exists by its ID
        """
        return task_id in self._tasks