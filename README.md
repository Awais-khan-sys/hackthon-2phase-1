# Todo In-Memory Python Console Application

This is a simple todo application with in-memory storage that follows clean architecture principles and is built with Python.

## Features

- Create, read, update, and delete tasks
- Toggle task completion status
- Sequential and deterministic task IDs that are never reused after deletion
- In-memory storage only (resets on application restart)
- Validation for task titles (no empty or whitespace-only titles)
- Intuitive CLI interface with menu-driven navigation

## Architecture

The application follows clean architecture principles with clear separation of concerns:

- **Models**: Define the data structures (Task model)
- **Services**: Contain business logic (TaskService)
- **Repositories**: Handle data storage (InMemoryTaskRepository)
- **Exceptions**: Define domain-specific error types
- **CLI**: User interface layer with input/output handling

## Domain Model

### Task
- `id`: integer (auto-generated, unique, sequential)
- `title`: string (required, non-empty, non-whitespace)
- `description`: string (optional)
- `completed`: boolean (default: false)

## CLI Usage

The application provides a user-friendly CLI interface with the following menu options:

1. **Add Task**: Create a new task with title and optional description
2. **View Tasks**: Display all tasks with status indicators (✅ for complete, ❌ for pending)
3. **Update Task**: Modify existing task title, description, or completion status
4. **Delete Task**: Remove a task with confirmation prompt
5. **Mark Complete/Incomplete**: Toggle the completion status of a task
6. **Exit**: Close the application

## Running the Application

To run the application, execute:

```bash
python -m src.todo_cli.main
```

## Error Handling

The application provides domain-specific exceptions:
- `TaskNotFound`: Raised when accessing a non-existent task
- `InvalidTaskData`: Raised when task data fails validation

## Project Structure

```
src/
├── todo_domain/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py
│   ├── exceptions/
│   │   ├── __init__.py
│   │   └── domain_errors.py
│   └── repositories/
│       ├── __init__.py
│       └── in_memory_task_repository.py
└── todo_cli/
    ├── __init__.py
    ├── main.py
    ├── cli/
    │   ├── __init__.py
    │   ├── menu.py
    │   ├── input_handler.py
    │   └── output_formatter.py
    └── controllers/
        ├── __init__.py
        └── task_controller.py
```