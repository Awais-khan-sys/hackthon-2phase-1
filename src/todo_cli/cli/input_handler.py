"""
Input handler for the Todo Console Application
"""
from typing import Optional
from ...todo_domain.exceptions.domain_errors import TaskNotFound, InvalidTaskData


class InputHandler:
    """
    Handles user input validation and processing for the CLI
    """

    @staticmethod
    def get_task_title() -> str:
        """
        Prompt user for task title and validate input
        """
        while True:
            title = input("Enter task title: ").strip()
            if title:
                return title
            print("Error: Task title cannot be empty. Please try again.")

    @staticmethod
    def get_task_description() -> Optional[str]:
        """
        Prompt user for task description (optional)
        """
        description = input("Enter task description (optional, press Enter to skip): ").strip()
        return description if description else None

    @staticmethod
    def get_task_id() -> int:
        """
        Prompt user for task ID and validate it's a positive integer
        """
        while True:
            try:
                task_id_input = input("Enter task ID: ").strip()
                task_id = int(task_id_input)
                if task_id > 0:
                    return task_id
                else:
                    print("Error: Task ID must be a positive number. Please try again.")
            except ValueError:
                print("Error: Please enter a valid number for task ID.")

    @staticmethod
    def get_updated_title() -> Optional[str]:
        """
        Prompt user for new task title (optional)
        """
        title = input("Enter new task title (optional, press Enter to keep current): ").strip()
        if not title:
            return None
        if title.strip():
            return title
        else:
            print("Error: Task title cannot be empty or just whitespace.")
            return None

    @staticmethod
    def get_updated_description() -> Optional[str]:
        """
        Prompt user for new task description (optional)
        """
        description = input("Enter new task description (optional, press Enter to keep current): ").strip()
        return description if description else None

    @staticmethod
    def confirm_deletion(task_title: str) -> bool:
        """
        Confirm with user before deleting a task
        """
        confirmation = input(f"Are you sure you want to delete task '{task_title}'? (y/N): ").strip().lower()
        return confirmation in ['y', 'yes']