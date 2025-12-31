# CLI Interface Contract

## Menu Interface Contract

### Main Menu Display
- **Method**: `display_main_menu() -> None`
- **Precondition**: None
- **Postcondition**: Main menu options are displayed to user
- **Output**: Clear numbered options (1-6) with descriptive labels
- **Errors**: None

### Menu Selection Processing
- **Method**: `process_menu_selection(selection: str) -> bool`
- **Precondition**: User has provided input
- **Postcondition**: Appropriate command handler is invoked
- **Returns**: True if valid selection, False if exit requested
- **Errors**: Handles invalid input gracefully

## Command Interface Contracts

### Add Task Command
- **Method**: `handle_add_task() -> None`
- **Precondition**: None
- **Postcondition**: New task created in domain layer
- **Input Flow**: Prompt for title → Validate → Prompt for description (optional) → Create task
- **Output**: Success message with task details
- **Errors**: Invalid title validation, domain layer exceptions

### View Tasks Command
- **Method**: `handle_view_tasks() -> None`
- **Precondition**: None
- **Postcondition**: Tasks displayed to user
- **Output**: Formatted list with status indicators (✅/❌)
- **Errors**: None

### Update Task Command
- **Method**: `handle_update_task() -> None`
- **Precondition**: None
- **Postcondition**: Task updated in domain layer
- **Input Flow**: Prompt for task ID → Validate → Prompt for new title (optional) → Validate → Update task
- **Output**: Success message with updated task details
- **Errors**: Invalid ID validation, invalid title validation, domain layer exceptions

### Delete Task Command
- **Method**: `handle_delete_task() -> None`
- **Precondition**: None
- **Postcondition**: Task removed from domain layer
- **Input Flow**: Prompt for task ID → Validate → Confirm deletion → Delete task
- **Output**: Success confirmation message
- **Errors**: Invalid ID validation, domain layer exceptions

### Toggle Task Completion Command
- **Method**: `handle_toggle_task_completion() -> None`
- **Precondition**: None
- **Postcondition**: Task completion status updated in domain layer
- **Input Flow**: Prompt for task ID → Validate → Toggle completion
- **Output**: Success message with new completion status
- **Errors**: Invalid ID validation, domain layer exceptions

### Exit Command
- **Method**: `handle_exit() -> None`
- **Precondition**: None
- **Postcondition**: Application terminates gracefully
- **Output**: None
- **Errors**: None

## Input/Output Contracts

### Input Validation
- **Method**: `validate_input(input_type: str, value: str) -> bool`
- **Precondition**: User has provided input
- **Postcondition**: Input validity determined
- **Returns**: True if valid, False if invalid
- **Errors**: None

### Output Formatting
- **Method**: `format_task_output(tasks: List[Task]) -> str`
- **Precondition**: List of tasks exists
- **Postcondition**: Formatted string representation created
- **Returns**: Formatted string with status indicators
- **Errors**: None

### Error Message Display
- **Method**: `display_error(message: str) -> None`
- **Precondition**: Error has occurred
- **Postcondition**: Error message displayed to user
- **Returns**: None
- **Errors**: None