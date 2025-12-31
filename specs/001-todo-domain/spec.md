# Todo In-Memory Python Console Application - Core Domain Specification

## Feature Description

Define ONLY the core domain, data model, and in-memory behavior for a Todo application. This specification excludes all CLI, UI, and user interaction details, focusing purely on the domain logic.

## User Scenarios & Testing

### Primary User Scenarios
- User creates a new todo task with a title and optional description
- User views a list of all todo tasks with their completion status
- User retrieves details of a specific todo task by ID
- User updates the title, description, or completion status of a task
- User deletes a specific todo task by ID
- User toggles the completion status of a task (mark as complete/incomplete)

### Edge Case Scenarios
- User attempts to create a task with an empty or whitespace-only title
- User attempts to retrieve, update, or delete a task that doesn't exist
- User provides invalid data when updating a task
- User attempts to toggle completion status of a non-existent task

## Functional Requirements

### Task Model Requirements
- **REQ-001**: The system shall maintain a Task model with the following attributes:
  - id: auto-generated, unique integer identifier
  - title: required, non-empty string
  - description: optional string
  - completed: boolean with default value of false

### Task Creation Requirements
- **REQ-002**: The system shall provide a function to create new tasks with a required title and optional description
- **REQ-003**: The system shall automatically assign a unique sequential ID to each new task
- **REQ-004**: The system shall reject task creation if the title is empty or contains only whitespace
- **REQ-005**: The system shall validate that the title is a non-empty string before creating a task

### Task Retrieval Requirements
- **REQ-006**: The system shall provide a function to retrieve all tasks in the system
- **REQ-007**: The system shall provide a function to retrieve a specific task by its ID
- **REQ-008**: The system shall return a controlled error when attempting to retrieve a non-existent task

### Task Update Requirements
- **REQ-009**: The system shall provide a function to update task attributes (title, description, completed status)
- **REQ-010**: The system shall validate that the title is not empty or whitespace-only when updating
- **REQ-011**: The system shall return a controlled error when attempting to update a non-existent task
- **REQ-012**: The system shall allow updating any combination of task attributes

### Task Deletion Requirements
- **REQ-013**: The system shall provide a function to delete a task by its ID
- **REQ-014**: The system shall return a controlled error when attempting to delete a non-existent task
- **REQ-015**: The system shall ensure that deleted task IDs are never reused

### Task Completion Requirements
- **REQ-016**: The system shall provide a function to toggle the completion status of a task
- **REQ-017**: The system shall return a controlled error when attempting to toggle completion of a non-existent task

### In-Memory Storage Requirements
- **REQ-018**: The system shall store all tasks in memory only, with no database or file persistence
- **REQ-019**: The system shall reset all data upon application restart
- **REQ-020**: The system shall maintain data integrity during concurrent operations

### Error Handling Requirements
- **REQ-021**: The system shall define and implement domain-level error types (e.g., TaskNotFound, InvalidTaskData)
- **REQ-022**: The system shall handle invalid data gracefully without crashing
- **REQ-023**: The system shall provide meaningful error messages for all failure scenarios

## Success Criteria

- 100% of task creation requests with valid data succeed within 10ms
- 95% of task retrieval requests succeed within 5ms
- 90% of task update/delete requests succeed within 10ms
- 0% application crashes due to invalid user input
- 100% of sequential ID assignments follow the deterministic pattern without reuse after deletion
- User can successfully manage a minimum of 1000 tasks in memory without performance degradation

## Key Entities

### Task
- **Attributes**:
  - id: integer (auto-generated, unique, sequential)
  - title: string (required, non-empty, non-whitespace)
  - description: string (optional)
  - completed: boolean (default: false)

### Domain Errors
- **TaskNotFound**: Thrown when attempting to access a task with a non-existent ID
- **InvalidTaskData**: Thrown when task data fails validation (e.g., empty title)

## Out of Scope

- CLI menus, printing, or input/output handling
- Command parsing or argument processing
- UI components or user interface elements
- File persistence or database storage
- Network communication or API endpoints
- Authentication or authorization mechanisms
- Logging or monitoring infrastructure

## Design Constraints

- The domain logic must follow clean code principles
- Strict separation between domain and interface logic must be maintained
- The domain must be CLI-agnostic and reusable across different interfaces
- The implementation must be deterministic and predictable

## Assumptions

- The application will run in a single-threaded context
- Memory capacity is sufficient for the expected number of tasks
- The application will not require data persistence across restarts
- All operations will be synchronous
- Task IDs will be assigned sequentially starting from 1

## Dependencies

- Python 3.13+ runtime environment
- Standard Python libraries for data structures
- No external dependencies required for domain logic