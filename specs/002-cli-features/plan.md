# Implementation Plan: Todo In-Memory Python Console Application - CLI Features

**Branch**: `002-cli-features` | **Date**: 2025-12-29 | **Spec**: [link to spec.md](../spec.md)

**Input**: Feature specification from `/specs/002-cli-features/spec.md`

## Summary

Implementation of the CLI interface for the Todo In-Memory Python Console Application. The CLI will provide a user-friendly menu-driven interface that allows users to interact with the core domain functionality through five main operations: Add Task, View Tasks, Update Task, Delete Task, and Mark Complete/Incomplete. The implementation will maintain clear separation from the domain logic while providing intuitive user interaction flows.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only (no external dependencies)
**Storage**: In-memory only (handled by domain layer)
**Testing**: pytest for unit and integration tests
**Target Platform**: Cross-platform console application
**Project Type**: Single console application
**Performance Goals**: Menu navigation under 100ms, command execution under 500ms
**Constraints**: <100ms response time for menu navigation, console-based interface only, no GUI components
**Scale/Scope**: Single-user console application, up to 10000 tasks in memory

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Follows Spec-Driven Development methodology as required by constitution
- ✅ No manual coding - all code will be generated via Claude Code
- ✅ Technology constraints compliance (Python 3.13+, console-based, in-memory only)
- ✅ Clean code principles will be followed
- ✅ Implementation maintains separation between domain and interface logic
- ✅ Implementation follows simple and readable code principles

## CLI Module Structure

### Documentation (this feature)

```text
specs/002-cli-features/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── todo_cli/
│   ├── __init__.py
│   ├── main.py          # Entry point and main menu loop
│   ├── cli/
│   │   ├── __init__.py
│   │   ├── menu.py      # Menu display and navigation logic
│   │   ├── input_handler.py  # Input validation and processing
│   │   └── output_formatter.py  # Task display and formatting
│   └── controllers/
│       ├── __init__.py
│       └── task_controller.py  # Command handlers that interface with domain layer
│
tests/
├── unit/
│   ├── test_menu.py
│   ├── test_input_handler.py
│   ├── test_output_formatter.py
│   └── test_task_controller.py
├── integration/
│   └── test_cli_integration.py
└── contract/
    └── test_cli_contracts.py
```

**Structure Decision**: Single console application structure selected with clear separation of concerns. The CLI layer includes menu display, input handling, output formatting, and command controllers. The controllers interface with the domain layer to perform actual operations, maintaining clear separation between interface and domain logic.

## Commands

### Command Mapping

- **Menu Option 1**: Add Task Command
  - Maps to: `task_controller.add_task()`
  - Input: Title (required), Description (optional)
  - Output: Success message with task details

- **Menu Option 2**: View Tasks Command
  - Maps to: `task_controller.view_tasks()`
  - Input: None
  - Output: Formatted task list with status indicators (✅/❌)

- **Menu Option 3**: Update Task Command
  - Maps to: `task_controller.update_task()`
  - Input: Task ID, New Title (optional), New Description (optional)
  - Output: Success message with updated task details

- **Menu Option 4**: Delete Task Command
  - Maps to: `task_controller.delete_task()`
  - Input: Task ID
  - Output: Success confirmation message

- **Menu Option 5**: Mark Complete/Incomplete Command
  - Maps to: `task_controller.toggle_task_completion()`
  - Input: Task ID
  - Output: Success message with new completion status

- **Menu Option 6**: Exit Command
  - Maps to: `menu.exit_application()`
  - Input: None
  - Output: Graceful exit message

## Task Flow

### Main Menu Flow
1. Display main menu with 6 numbered options
2. Wait for user input
3. Validate input is a valid menu option (1-6)
4. Execute corresponding command handler
5. Return to main menu after each operation (except exit)

### Add Task Flow
1. Prompt user for task title
2. Validate title is not empty or whitespace-only
3. Prompt for optional description
4. Call domain layer to create task
5. Display success message
6. Return to main menu

### View Tasks Flow
1. Call domain layer to retrieve all tasks
2. Format tasks for display with status indicators
3. Display formatted task list
4. Return to main menu

### Update Task Flow
1. Prompt user for task ID
2. Validate task ID is numeric
3. Call domain layer to retrieve task
4. Prompt for new title (optional)
5. Prompt for new description (optional)
6. Validate title if provided (not empty or whitespace-only)
7. Call domain layer to update task
8. Display success message
9. Return to main menu

### Delete Task Flow
1. Prompt user for task ID
2. Validate task ID is numeric
3. Call domain layer to retrieve task
4. Confirm deletion with user
5. Call domain layer to delete task
6. Display success message
7. Return to main menu

### Toggle Completion Flow
1. Prompt user for task ID
2. Validate task ID is numeric
3. Call domain layer to toggle completion status
4. Display success message with new status
5. Return to main menu

## Execution Order

### Phase 1: Setup (T001-T003)
- Initialize project structure
- Set up dependencies and imports
- Create basic entry point

### Phase 2: Foundational (T004-T008)
- Implement input handler with validation
- Implement output formatter with display logic
- Implement menu navigation
- Create task controller interface to domain layer
- Set up error handling framework

### Phase 3: Core Commands (T009-T014)
- Implement Add Task command
- Implement View Tasks command
- Implement Update Task command
- Implement Delete Task command
- Implement Mark Complete/Incomplete command
- Implement Exit command

### Phase 4: Integration (T015-T017)
- Integrate all components into main menu loop
- Add comprehensive error handling
- Add user-friendly prompts and messages

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be needed**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Controller pattern | Required to maintain separation between CLI and domain logic | Direct calls to domain layer would couple interface to implementation |