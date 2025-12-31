# Quickstart: Todo In-Memory Python Console Application

## Project Setup

1. Ensure Python 3.13+ is installed on your system
2. Create a new Python project using UV:
   ```bash
   uv init
   ```

## Project Structure

The project follows a clean architecture pattern with clear separation of concerns:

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
```

## Core Components

### Task Model
- Represents the core entity with id, title, description, and completion status
- Contains validation logic for required fields

### Task Service
- Orchestrates task operations
- Handles business logic and validation
- Coordinates between models and repositories

### In-Memory Repository
- Manages storage of tasks in memory
- Handles ID generation and assignment
- Provides CRUD operations for tasks

### Domain Exceptions
- Defines custom exception types for domain-specific errors
- Provides controlled error handling

## Key Implementation Notes

- All task IDs are sequentially generated and never reused after deletion
- Tasks are stored in memory only and reset on application restart
- The domain logic is completely separated from CLI interface concerns
- All operations maintain data integrity and provide controlled error handling