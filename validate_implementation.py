"""
Test script to validate the todo domain functionality
"""
from src.todo_domain.models.task import Task
from src.todo_domain.repositories.in_memory_task_repository import InMemoryTaskRepository
from src.todo_domain.services.task_service import TaskService
from src.todo_domain.exceptions.domain_errors import TaskNotFound, InvalidTaskData


def test_task_creation_and_retrieval():
    """Test User Story 1: Create and Retrieve Tasks"""
    print("Testing User Story 1: Create and Retrieve Tasks")

    # Initialize repository and service
    repository = InMemoryTaskRepository()
    service = TaskService(repository)

    # Create a task
    task = service.create_task("Test task", "This is a test task")
    print(f"Created task: ID={task.id}, Title='{task.title}', Description='{task.description}', Completed={task.completed}")

    # Retrieve the task by ID
    retrieved_task = service.get_task(task.id)
    print(f"Retrieved task: ID={retrieved_task.id}, Title='{retrieved_task.title}'")
    assert retrieved_task.id == task.id
    assert retrieved_task.title == task.title

    # Get all tasks
    all_tasks = service.get_all_tasks()
    print(f"All tasks count: {len(all_tasks)}")
    assert len(all_tasks) == 1

    # Test validation - empty title should raise InvalidTaskData
    try:
        service.create_task("")
        assert False, "Should have raised InvalidTaskData"
    except InvalidTaskData:
        print("Correctly validated empty title")

    # Test validation - whitespace-only title should raise InvalidTaskData
    try:
        service.create_task("   ")
        assert False, "Should have raised InvalidTaskData"
    except InvalidTaskData:
        print("Correctly validated whitespace-only title")

    print("PASS: User Story 1 tests passed\n")


def test_task_update_and_delete():
    """Test User Story 2: Update and Delete Tasks"""
    print("Testing User Story 2: Update and Delete Tasks")

    # Initialize repository and service
    repository = InMemoryTaskRepository()
    service = TaskService(repository)

    # Create a task
    task = service.create_task("Original title", "Original description")
    print(f"Created task: ID={task.id}, Title='{task.title}', Description='{task.description}'")

    # Update the task
    updated_task = service.update_task(task.id, "Updated title", "Updated description", True)
    print(f"Updated task: ID={updated_task.id}, Title='{updated_task.title}', Description='{updated_task.description}', Completed={updated_task.completed}")
    assert updated_task.title == "Updated title"
    assert updated_task.description == "Updated description"
    assert updated_task.completed == True

    # Delete the task
    result = service.delete_task(task.id)
    print(f"Delete result: {result}")
    assert result == True

    # Verify task is deleted
    try:
        service.get_task(task.id)
        assert False, "Should have raised TaskNotFound"
    except TaskNotFound:
        print("Task correctly deleted")

    print("PASS: User Story 2 tests passed\n")


def test_task_toggle_completion():
    """Test User Story 3: Toggle Task Completion"""
    print("Testing User Story 3: Toggle Task Completion")

    # Initialize repository and service
    repository = InMemoryTaskRepository()
    service = TaskService(repository)

    # Create a task
    task = service.create_task("Toggle test")
    print(f"Created task: ID={task.id}, Completed={task.completed}")
    assert task.completed == False

    # Toggle completion
    toggled_task = service.toggle_task_completion(task.id)
    print(f"After toggle: ID={toggled_task.id}, Completed={toggled_task.completed}")
    assert toggled_task.completed == True

    # Toggle again
    toggled_task2 = service.toggle_task_completion(task.id)
    print(f"After second toggle: ID={toggled_task2.id}, Completed={toggled_task2.completed}")
    assert toggled_task2.completed == False

    print("PASS: User Story 3 tests passed\n")


def test_sequential_id_management():
    """Test User Story 4: Sequential ID Management"""
    print("Testing User Story 4: Sequential ID Management")

    # Initialize repository and service
    repository = InMemoryTaskRepository()
    service = TaskService(repository)

    # Create multiple tasks and verify sequential IDs
    task1 = service.create_task("First task")
    task2 = service.create_task("Second task")
    task3 = service.create_task("Third task")

    print(f"Task1 ID: {task1.id}, Task2 ID: {task2.id}, Task3 ID: {task3.id}")
    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3

    # Delete middle task
    service.delete_task(task2.id)

    # Create another task - should get the next ID, not reuse the deleted one
    task4 = service.create_task("Fourth task")
    print(f"Task4 ID: {task4.id}")
    assert task4.id == 4  # Should be 4, not reuse 2

    # Verify other IDs still work
    retrieved_task1 = service.get_task(task1.id)
    assert retrieved_task1.id == 1

    retrieved_task3 = service.get_task(task3.id)
    assert retrieved_task3.id == 3

    print("PASS: User Story 4 tests passed\n")


if __name__ == "__main__":
    print("Starting validation tests for Todo Domain...\n")

    test_task_creation_and_retrieval()
    test_task_update_and_delete()
    test_task_toggle_completion()
    test_sequential_id_management()

    print("SUCCESS: All validation tests passed! The Todo Domain implementation is working correctly.")