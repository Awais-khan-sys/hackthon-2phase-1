# Task Domain API Contract

## Task Entity Contract

### Properties
- `id`: integer, required, auto-generated, unique, sequential
- `title`: string, required, non-empty after trimming
- `description`: string, optional
- `completed`: boolean, default false

## Operations Contract

### Create Task
- **Method**: `create_task(title: str, description: str = None) -> Task`
- **Precondition**: title is not empty or whitespace-only
- **Postcondition**: New task exists with unique sequential ID
- **Returns**: Task object with assigned ID
- **Errors**: InvalidTaskData if title validation fails

### Get Task by ID
- **Method**: `get_task(task_id: int) -> Task`
- **Precondition**: task_id exists in repository
- **Postcondition**: None
- **Returns**: Task object
- **Errors**: TaskNotFound if task_id doesn't exist

### Get All Tasks
- **Method**: `get_all_tasks() -> List[Task]`
- **Precondition**: None
- **Postcondition**: None
- **Returns**: List of all tasks
- **Errors**: None

### Update Task
- **Method**: `update_task(task_id: int, title: str = None, description: str = None, completed: bool = None) -> Task`
- **Precondition**: task_id exists, title is not empty if provided
- **Postcondition**: Task properties updated
- **Returns**: Updated Task object
- **Errors**: TaskNotFound if task_id doesn't exist, InvalidTaskData if validation fails

### Delete Task
- **Method**: `delete_task(task_id: int) -> bool`
- **Precondition**: task_id exists
- **Postcondition**: Task removed from repository, ID never reused
- **Returns**: True if successful
- **Errors**: TaskNotFound if task_id doesn't exist

### Toggle Task Completion
- **Method**: `toggle_task_completion(task_id: int) -> Task`
- **Precondition**: task_id exists
- **Postcondition**: Task completion status flipped
- **Returns**: Updated Task object
- **Errors**: TaskNotFound if task_id doesn't exist