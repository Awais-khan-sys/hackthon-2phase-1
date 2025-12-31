"""
Demo script to showcase the CLI functionality of the Todo Console Application
"""
import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from src.todo_domain.repositories.in_memory_task_repository import InMemoryTaskRepository
from src.todo_domain.services.task_service import TaskService
from src.todo_cli.controllers.task_controller import TaskController
from src.todo_cli.cli.output_formatter import OutputFormatter


def demo_cli_functionality():
    print("=== Todo Console Application Demo ===\n")

    # Initialize the domain and CLI components
    repository = InMemoryTaskRepository()
    task_service = TaskService(repository)
    task_controller = TaskController(task_service)
    formatter = OutputFormatter()

    print("1. ADDING TASKS:")
    print("-" * 20)

    # Add some tasks
    task1 = task_controller.add_task("Buy groceries", "Milk, bread, eggs")
    formatter.display_add_task_success(task1)

    task2 = task_controller.add_task("Complete project", "Finish the CLI implementation")
    formatter.display_add_task_success(task2)

    task3 = task_controller.add_task("Call dentist", "Schedule appointment")
    formatter.display_add_task_success(task3)

    print("\n2. VIEWING ALL TASKS:")
    print("-" * 25)

    # View all tasks
    all_tasks = task_controller.view_tasks()
    formatter.display_tasks(all_tasks)

    print("\n3. UPDATING A TASK:")
    print("-" * 20)

    # Update a task
    updated_task = task_controller.update_task(task2.id, "Complete CLI project", "Finish the CLI implementation and test it", True)
    formatter.display_update_task_success(updated_task)

    print("\n4. TOGGLING TASK COMPLETION:")
    print("-" * 30)

    # Toggle task completion
    toggled_task = task_controller.toggle_task_completion(task1.id)
    formatter.display_toggle_task_success(toggled_task)

    print("\n5. VIEWING TASKS AFTER CHANGES:")
    print("-" * 35)

    # View all tasks again to see changes
    all_tasks = task_controller.view_tasks()
    formatter.display_tasks(all_tasks)

    print("\n6. DELETING A TASK:")
    print("-" * 20)

    # Delete a task
    task_controller.delete_task(task3.id)
    formatter.display_delete_task_success(task3.id)

    print("\n7. FINAL TASK LIST:")
    print("-" * 20)

    # View final task list
    final_tasks = task_controller.view_tasks()
    formatter.display_tasks(final_tasks)

    print("\n=== Demo completed successfully! ===")
    print("\nThe CLI application provides a complete interface with:")
    print("- Menu-driven navigation")
    print("- Add, View, Update, Delete operations")
    print("- Toggle completion status")
    print("- Input validation and error handling")
    print("- Clear status indicators ([X] for complete, [ ] for pending)")


if __name__ == "__main__":
    demo_cli_functionality()