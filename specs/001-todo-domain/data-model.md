# Data Model: Todo In-Memory Python Console Application

## Task Entity

### Attributes
- **id**: integer
  - Auto-generated, unique, sequential identifier
  - Never reused after deletion
  - Required for all operations
- **title**: string
  - Required, non-empty, non-whitespace
  - Minimum length: 1 character after trimming
  - Validation: Reject empty or whitespace-only titles
- **description**: string
  - Optional field
  - Can be empty or null-equivalent
  - No validation constraints
- **completed**: boolean
  - Default value: false
  - Represents task completion status
  - Can be toggled between true/false

### State Transitions
- **Creation**: New task with completed=false by default
- **Update**: Any attribute can be modified (except id)
- **Toggle Completion**: Switches completed status from current value to opposite
- **Deletion**: Task removed from storage, ID never reused

### Validation Rules
- Title must not be empty or whitespace-only
- ID must exist for retrieval, update, or deletion operations
- ID must be positive integer
- Task must exist for update, deletion, or toggle operations

## Domain Errors

### TaskNotFound
- **Trigger**: Attempting to access a task with non-existent ID
- **Context**: Retrieval, update, delete, or toggle operations
- **Recovery**: User must provide valid task ID

### InvalidTaskData
- **Trigger**: Attempting to create or update task with invalid data
- **Context**: Creation or update operations with empty title
- **Recovery**: User must provide valid task data

## Relationships
- No relationships between tasks
- Each task is independent
- All operations are self-contained per task