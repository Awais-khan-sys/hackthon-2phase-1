"""
Output formatter for the Todo Console Application
"""
from typing import List
from ...todo_domain.models.task import Task


class OutputFormatter:
    """
    Formats output for display to users in the CLI
    """

    @staticmethod
    def display_main_menu():
        """
        Display the main menu options
        """
        print("\n" + "="*40)
        print("Todo Console Application")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete/Incomplete")
        print("6. Exit")
        print("="*40)

    @staticmethod
    def display_tasks(tasks: List[Task]):
        """
        Display a list of tasks with proper formatting and status indicators
        """
        if not tasks:
            print("\nNo tasks found.")
            return

        print(f"\n{'ID':<4} {'Status':<8} {'Title':<20} {'Description'}")
        print("-" * 60)

        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            description = task.description if task.description else ""
            print(f"{task.id:<4} {status:<8} {task.title:<20} {description}")

    @staticmethod
    def display_add_task_success(task: Task):
        """
        Display success message after adding a task
        """
        status = "[X]" if task.completed else "[ ]"
        print(f"\nTask added successfully!")
        print(f"ID: {task.id}, Title: {task.title}, Status: {status}")

    @staticmethod
    def display_update_task_success(task: Task):
        """
        Display success message after updating a task
        """
        status = "[X]" if task.completed else "[ ]"
        print(f"\nTask updated successfully!")
        print(f"ID: {task.id}, Title: {task.title}, Status: {status}")

    @staticmethod
    def display_delete_task_success(task_id: int):
        """
        Display success message after deleting a task
        """
        print(f"\nTask {task_id} deleted successfully!")

    @staticmethod
    def display_toggle_task_success(task: Task):
        """
        Display success message after toggling task completion
        """
        status = "[X]" if task.completed else "[ ]"
        print(f"\nTask {task.id} completion status updated to {status}!")
        print(f"ID: {task.id}, Title: {task.title}, Status: {status}")

    @staticmethod
    def display_error(message: str):
        """
        Display error message to user
        """
        print(f"\nError: {message}")

    @staticmethod
    def display_message(message: str):
        """
        Display a general message to user
        """
        print(f"\n{message}")