---
description: "Task list for Todo In-Memory Python Console Application - Core Domain"
---

# Tasks: Todo In-Memory Python Console Application - Core Domain

**Input**: Design documents from `/specs/001-todo-domain/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 Initialize Python project with proper directory structure
- [x] T003 [P] Create src/todo_domain/ package structure

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create src/todo_domain/exceptions/__init__.py
- [x] T005 [P] Create src/todo_domain/exceptions/domain_errors.py
- [x] T006 Create src/todo_domain/models/__init__.py
- [x] T007 Create src/todo_domain/services/__init__.py
- [x] T008 Create src/todo_domain/repositories/__init__.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and Retrieve Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new tasks and retrieve them by ID or list all tasks

**Independent Test**: Create a task and verify it can be retrieved by ID and appears in the list of all tasks

### Implementation for User Story 1

- [x] T009 [P] [US1] Create Task model in src/todo_domain/models/task.py
- [x] T010 [P] [US1] Create in-memory task repository in src/todo_domain/repositories/in_memory_task_repository.py
- [x] T011 [US1] Implement task service with create and retrieve methods in src/todo_domain/services/task_service.py
- [x] T012 [US1] Add validation for empty/whitespace-only titles in task creation
- [x] T013 [US1] Test task creation and retrieval functionality

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P2)

**Goal**: Enable users to update existing tasks and delete tasks by ID

**Independent Test**: Update a task's properties and verify changes persist; delete a task and verify it's no longer retrievable

### Implementation for User Story 2

- [x] T014 [P] [US2] Add update functionality to task service in src/todo_domain/services/task_service.py
- [x] T015 [P] [US2] Add delete functionality to task repository in src/todo_domain/repositories/in_memory_task_repository.py
- [x] T016 [US2] Implement update method in src/todo_domain/services/task_service.py
- [x] T017 [US2] Implement delete method in src/todo_domain/services/task_service.py
- [x] T018 [US2] Add validation for update operations in src/todo_domain/services/task_service.py
- [x] T019 [US2] Test task update and deletion functionality

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Toggle Task Completion (Priority: P3)

**Goal**: Enable users to toggle the completion status of tasks

**Independent Test**: Toggle a task's completion status and verify the change persists

### Implementation for User Story 3

- [x] T020 [P] [US3] Add toggle completion functionality to task service in src/todo_domain/services/task_service.py
- [x] T021 [US3] Implement toggle completion method in src/todo_domain/services/task_service.py
- [x] T022 [US3] Add validation for toggle operations in src/todo_domain/services/task_service.py
- [x] T023 [US3] Test task completion toggle functionality

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Sequential ID Management (Priority: P4)

**Goal**: Ensure task IDs are sequential, deterministic, and never reused after deletion

**Independent Test**: Create and delete tasks, verify IDs follow sequential pattern and are never reused

### Implementation for User Story 4

- [x] T024 [P] [US4] Implement sequential ID generator in src/todo_domain/repositories/in_memory_task_repository.py
- [x] T025 [US4] Ensure deleted IDs are never reused in src/todo_domain/repositories/in_memory_task_repository.py
- [x] T026 [US4] Test sequential ID generation and non-reuse after deletion

**Checkpoint**: All user stories should now be fully functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T027 [P] Add comprehensive error handling across all components
- [x] T028 [P] Add docstrings to all public methods and classes
- [x] T029 Create README.md with project overview and usage instructions
- [x] T030 Run quickstart validation to ensure all functionality works as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on Task model and repository from US1
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on Task model and service from US1
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Depends on repository from US1

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all components for User Story 1 together:
Task: "Create Task model in src/todo_domain/models/task.py"
Task: "Create in-memory task repository in src/todo_domain/repositories/in_memory_task_repository.py"
Task: "Implement task service with create and retrieve methods in src/todo_domain/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence