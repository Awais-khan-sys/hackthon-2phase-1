"""
Domain-specific exceptions for the Todo application
"""


class TaskNotFound(Exception):
    """
    Raised when attempting to access a task that doesn't exist
    """
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class InvalidTaskData(Exception):
    """
    Raised when task data fails validation
    """
    def __init__(self, message: str):
        super().__init__(message)