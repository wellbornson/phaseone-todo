# Feature Specification: Todo In-Memory Python Console App

**Feature Branch**: `001-basic-memory-todo`  
**Created**: 2025-12-28  
**Status**: Draft  
**Input**: User description provided via CLI.

## Feature Overview

This feature implements Phase 1 of "The Evolution of Todo" project: a basic command-line interface (CLI) application for managing tasks. The application runs entirely in memory, storing tasks in a list or dictionary structure that resets upon application exit. The primary goal is to demonstrate Spec-Driven Development (SDD) with AI-generated code, establishing the foundation for future evolutionary phases (persistence, database, distributed systems).

The application will be built using Python 3.13+ and managed with `uv`. It will provide a simple interactive loop where users can issue commands to manage their todo list.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add a Task (Priority: P1)

As a user, I want to add a task with a title and description so that I can track what I need to do.

**Why this priority**: Fundamental capability; without tasks, the system has no value.

**Independent Test**: Can be tested by starting the app, selecting "add", entering details, and verifying the operation completes without error.

**Acceptance Scenarios**:

1. **Given** the application is running and showing the main menu, **When** the user selects "add" and provides a valid title and description, **Then** the task is saved in memory with a unique ID and "incomplete" status, and a success message is displayed.
2. **Given** the add task prompt, **When** the user provides empty input for the title, **Then** the system prompts again or shows an error (title is required).

---

### User Story 2 - View Task List (Priority: P1)

As a user, I want to view all my tasks with their status so that I can see what is pending and what is done.

**Why this priority**: Core visibility feature needed to verify additions and monitor progress.

**Independent Test**: Can be tested by adding a few tasks and then selecting "list" to verify they appear correctly.

**Acceptance Scenarios**:

1. **Given** tasks exist in memory, **When** the user selects "list" or "view", **Then** the system displays a formatted table/list showing ID, Title, Description, and Completion Status (e.g., `[ ]` or `[x]`) for all tasks.
2. **Given** no tasks exist, **When** the user selects "list", **Then** the system displays a friendly "no tasks found" message.

---

### User Story 3 - Mark Task as Complete (Priority: P2)

As a user, I want to mark a task as complete so that I can track my progress.

**Why this priority**: Key workflow step in task management.

**Independent Test**: Can be tested by adding a task, listing it (status: incomplete), marking it complete, and listing it again (status: complete).

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists and is incomplete, **When** the user selects "complete" and enters ID 1, **Then** the task status updates to "complete" and the list view reflects this change.
2. **Given** a task is already complete, **When** the user marks it complete again, **Then** the system informs the user it is already done (or simply keeps it complete).
3. **Given** the user enters a non-existent ID, **Then** the system displays an "ID not found" error message.

---

### User Story 4 - Update Task Details (Priority: P2)

As a user, I want to update a task's details if I made a mistake or requirements changed.

**Why this priority**: flexibility for user data entry errors.

**Independent Test**: Add task, update it, view list to verify changes.

**Acceptance Scenarios**:

1. **Given** a task exists, **When** the user selects "update", provides the ID, and enters a new title/description, **Then** the task is updated with the new values.
2. **Given** the update prompt, **When** the user enters a non-existent ID, **Then** the system shows an error message.

---

### User Story 5 - Delete Task (Priority: P3)

As a user, I want to delete a task I no longer need so that my list remains uncluttered.

**Why this priority**: Maintenance feature, slightly less critical than creation/completion for a basic flow but essential for long-term usage.

**Independent Test**: Add task, delete it, view list to verify it's gone.

**Acceptance Scenarios**:

1. **Given** a task exists with ID 1, **When** the user selects "delete" and enters ID 1, **Then** the task is removed from memory and no longer appears in the list.
2. **Given** the user enters a non-existent ID, **Then** the system shows an error message.

### Edge Cases

- **Invalid IDs**: Entering non-numeric or out-of-range IDs during update/delete/complete operations.
- **Empty Inputs**: Entering empty strings for task titles.
- **Exit Command**: Ensuring the application exits cleanly when the user types 'exit'.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a menu-driven console interface accepting commands (add, list, update, delete, complete, exit).
- **FR-002**: System MUST store tasks in-memory (list or dictionary); data is not persisted after exit.
- **FR-003**: System MUST assign a unique, auto-incrementing integer ID to each new task.
- **FR-004**: System MUST allow adding a task with at least a Title and Description.
- **FR-005**: System MUST allow viewing all tasks, displaying ID, Title, Description, and Status.
- **FR-006**: System MUST allow updating a task's Title and Description by referencing its ID.
- **FR-007**: System MUST allow deleting a task by referencing its ID.
- **FR-008**: System MUST allow toggling the completion status of a task by referencing its ID.
- **FR-009**: System MUST handle invalid inputs gracefully (e.g., non-numeric IDs) without crashing, displaying an error message to the user.

### Non-Functional Requirements

- **NFR-001**: Code MUST be compatible with Python 3.13+.
- **NFR-002**: Project MUST use `uv` for dependency management (even if no external deps for this phase, the structure must exist).
- **NFR-003**: Source code MUST be structured with a main entry point (e.g., `src/main.py`) and logic separation (e.g., `src/todo.py`).
- **NFR-004**: Code MUST follow PEP 8 style guidelines.
- **NFR-005**: All implementation MUST be generated via Gemini CLI (no manual coding).

### Key Entities

- **Task**: Represents a todo item. Attributes: ID (int), Title (str), Description (str), Is_Complete (bool).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A user can successfully perform a full lifecycle of a task (Add -> List -> Update -> Complete -> Delete) in a single session without errors.
- **SC-002**: The application handles 100% of invalid ID inputs (e.g., "abc", "-1", "999" when not exists) by displaying a readable error message instead of crashing.
- **SC-003**: The application starts and presents the main menu in under 1 second.