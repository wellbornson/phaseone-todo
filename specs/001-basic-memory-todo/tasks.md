# Tasks: Basic Memory Todo App

**Feature Branch**: `001-basic-memory-todo`
**Feature Spec**: [spec.md](./spec.md)
**Implementation Plan**: [plan.md](./plan.md)

## Summary

This task list guides the implementation of the basic in-memory Todo application. It is structured by User Story priority to ensuring an incremental delivery of value. The implementation focuses on two main files: `src/main.py` (CLI Interface) and `src/todo.py` (Business Logic).

## Dependencies

```mermaid
graph TD
    Setup[Phase 1: Setup] --> Foundation[Phase 2: Foundation]
    Foundation --> US1[Phase 3: US1 Add Task]
    Foundation --> US2[Phase 3: US2 View List]
    US1 --> US3[Phase 4: US3 Complete Task]
    US2 --> US3
    US3 --> US4[Phase 5: US4 Update Task]
    US4 --> US5[Phase 6: US5 Delete Task]
    US5 --> Polish[Phase 7: Polish]
```

## Phase 1: Setup

*Goal: Initialize the project environment and structure.*

- [x] T001 Initialize uv project and gitignore in root
- [x] T002 Create empty source files `src/main.py` and `src/todo.py`
- [x] T003 Create empty test files `tests/__init__.py`, `tests/test_todo.py`, `tests/test_main.py`

## Phase 2: Foundation

*Goal: Implement the core state management logic required by all features.*

- [x] T004 [P] Create `Task` dataclass in `src/todo.py` (id, title, description, completed)
- [x] T005 [P] Implement `TaskManager` class in `src/todo.py` with init logic (tasks dict, next_id counter)
- [x] T006 Create unit tests for Task instantiation in `tests/test_todo.py`

## Phase 3: User Story 1 & 2 (Add & View)

*Goal: A user can add tasks and see them listed. This is the MVP.*

**User Stories**:
- US1: Add a Task (Priority P1)
- US2: View Task List (Priority P1)

**Independent Test**: Run app, Add "Test Task", List tasks -> See "Test Task".

- [x] T007 [US1] Implement `add_task` method in `TaskManager` (`src/todo.py`)
- [x] T008 [US1] Add unit tests for `add_task` in `tests/test_todo.py`
- [x] T009 [US2] Implement `get_all_tasks` method in `TaskManager` (`src/todo.py`)
- [x] T010 [US2] Add unit tests for `get_all_tasks` in `tests/test_todo.py`
- [x] T011 [US1] Implement interactive CLI loop in `src/main.py` (start/exit)
- [x] T012 [US1] Add `add` command handler in `src/main.py` (prompt title/desc)
- [x] T013 [US2] Add `list` command handler in `src/main.py` (format output table)

## Phase 4: User Story 3 (Complete Task)

*Goal: A user can mark tasks as done.*

**User Stories**:
- US3: Mark Task as Complete (Priority P2)

**Independent Test**: Add task, Mark complete (ID 1), List tasks -> See [x] status.

- [x] T014 [US3] Implement `mark_complete` method in `TaskManager` (`src/todo.py`)
- [x] T015 [US3] Add unit tests for `mark_complete` (success & not found) in `tests/test_todo.py`
- [x] T016 [US3] Add `complete` command handler in `src/main.py` (prompt ID)

## Phase 5: User Story 4 (Update Task)

*Goal: A user can correct mistakes.*

**User Stories**:
- US4: Update Task Details (Priority P2)

**Independent Test**: Add task, Update title, List tasks -> See new title.

- [x] T017 [US4] Implement `update_task` method in `TaskManager` (`src/todo.py`)
- [x] T018 [US4] Add unit tests for `update_task` in `tests/test_todo.py`
- [x] T019 [US4] Add `update` command handler in `src/main.py` (prompt ID, new title/desc)

## Phase 6: User Story 5 (Delete Task)

*Goal: A user can remove tasks.*

**User Stories**:
- US5: Delete Task (Priority P3)

**Independent Test**: Add task, Delete it, List tasks -> Task gone.

- [x] T020 [US5] Implement `delete_task` method in `TaskManager` (`src/todo.py`)
- [x] T021 [US5] Add unit tests for `delete_task` in `tests/test_todo.py`
- [x] T022 [US5] Add `delete` command handler in `src/main.py` (prompt ID)

## Phase 7: Polish & Cross-Cutting

*Goal: Ensure robustness and UX quality.*

- [x] T023 Implement robust error handling in CLI loop (catch non-numeric IDs) in `src/main.py`
- [x] T024 Verify PEP 8 compliance across all files
- [x] T025 Update README.md with usage instructions matching final implementation

## Implementation Strategy

1. **Strict Separation**: Logic in `todo.py` MUST be implemented and tested before CLI in `main.py` calls it.
2. **Incremental**: Phases 3-6 build upon each other. Do not jump ahead.
3. **No Persistence**: Ensure no file I/O code is generated.
4. **Generated Code**: All code changes via Gemini CLI.