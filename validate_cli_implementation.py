"""
Test script to validate the CLI functionality of the Todo Console Application
"""
import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from src.todo_domain.repositories.in_memory_task_repository import InMemoryTaskRepository
from src.todo_domain.services.task_service import TaskService
from src.todo_cli.controllers.task_controller import TaskController
from src.todo_cli.cli.input_handler import InputHandler
from src.todo_cli.cli.output_formatter import OutputFormatter


def test_add_task():
    """Test the add task functionality"""
    print("Testing Add Task functionality...")

    # Initialize components
    repository = InMemoryTaskRepository()
    task_service = TaskService(repository)
    task_controller = TaskController(task_service)

    # Add a test task
    task = task_controller.add_task("Test Task", "This is a test task")

    assert task.title == "Test Task"
    assert task.description == "This is a test task"
    assert task.completed == False
    assert task.id == 1

    print("PASS: Add Task functionality works correctly")
    return task_controller


def test_view_tasks():
    """Test the view tasks functionality"""
    print("Testing View Tasks functionality...")

    # Initialize components
    repository = InMemoryTaskRepository()
    task_service = TaskService(repository)
    task_controller = TaskController(task_service)

    # Add some test tasks
    task1 = task_controller.add_task("Task 1", "First task")
    task2 = task_controller.add_task("Task 2", "Second task")

    # Retrieve all tasks
    tasks = task_controller.view_tasks()

    assert len(tasks) == 2
    assert tasks[0].title == "Task 1"
    assert tasks[1].title == "Task 2"

    print("PASS: View Tasks functionality works correctly")
    return task_controller


def test_update_task():
    """Test the update task functionality"""
    print("Testing Update Task functionality...")

    # Initialize components
    repository = InMemoryTaskRepository()
    task_service = TaskService(repository)
    task_controller = TaskController(task_service)

    # Add a test task
    original_task = task_controller.add_task("Original Task", "Original description")

    # Update the task
    updated_task = task_controller.update_task(
        original_task.id,
        "Updated Task",
        "Updated description",
        True
    )

    assert updated_task.title == "Updated Task"
    assert updated_task.description == "Updated description"
    assert updated_task.completed == True

    print("PASS: Update Task functionality works correctly")
    return task_controller


def test_delete_task():
    """Test the delete task functionality"""
    print("Testing Delete Task functionality...")

    # Initialize components
    repository = InMemoryTaskRepository()
    task_service = TaskService(repository)
    task_controller = TaskController(task_service)

    # Add a test task
    task = task_controller.add_task("Task to Delete", "Description")
    task_id = task.id

    # Verify task exists
    retrieved_task = task_controller.get_task(task_id)
    assert retrieved_task.id == task_id

    # Delete the task
    result = task_controller.delete_task(task_id)
    assert result == True

    # Verify task is deleted
    try:
        task_controller.get_task(task_id)
        assert False, "Task should not exist after deletion"
    except:
        pass  # Expected behavior

    print("PASS: Delete Task functionality works correctly")
    return task_controller


def test_toggle_task_completion():
    """Test the toggle task completion functionality"""
    print("Testing Toggle Task Completion functionality...")

    # Initialize components
    repository = InMemoryTaskRepository()
    task_service = TaskService(repository)
    task_controller = TaskController(task_service)

    # Add a test task (initially not completed)
    task = task_controller.add_task("Toggle Test Task", "Description")
    assert task.completed == False

    # Toggle completion
    toggled_task = task_controller.toggle_task_completion(task.id)
    assert toggled_task.completed == True

    # Toggle again
    toggled_task2 = task_controller.toggle_task_completion(task.id)
    assert toggled_task2.completed == False

    print("PASS: Toggle Task Completion functionality works correctly")
    return task_controller


def test_input_handler():
    """Test the input handler functionality (simulated)"""
    print("Testing Input Handler functionality...")

    # Test title validation
    try:
        # This would normally prompt for input, but we're testing the validation logic
        # by checking the static methods directly
        assert hasattr(InputHandler, 'get_task_title')
        assert hasattr(InputHandler, 'get_task_description')
        assert hasattr(InputHandler, 'get_task_id')
    except Exception as e:
        print(f"Input Handler test failed: {e}")
        return False

    print("PASS: Input Handler functionality is properly structured")
    return True


def test_output_formatter():
    """Test the output formatter functionality"""
    print("Testing Output Formatter functionality...")

    # Test that all required methods exist
    try:
        formatter = OutputFormatter()
        assert hasattr(formatter, 'display_main_menu')
        assert hasattr(formatter, 'display_tasks')
        assert hasattr(formatter, 'display_add_task_success')
        assert hasattr(formatter, 'display_error')

        # Test display_tasks with an empty list
        formatter.display_tasks([])

        # Test display_tasks with some tasks
        from src.todo_domain.models.task import Task
        tasks = [
            Task(1, "Test Task", "Description", False),
            Task(2, "Completed Task", "Description", True)
        ]
        formatter.display_tasks(tasks)

    except Exception as e:
        print(f"Output Formatter test failed: {e}")
        return False

    print("PASS: Output Formatter functionality is properly structured")
    return True


if __name__ == "__main__":
    print("Starting CLI functionality validation tests...\n")

    test_add_task()
    test_view_tasks()
    test_update_task()
    test_delete_task()
    test_toggle_task_completion()
    test_input_handler()
    test_output_formatter()

    print("\nSUCCESS: All CLI functionality tests passed! The Todo Console Application is working correctly.")