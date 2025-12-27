# Data Model: Todo App (Phase 1)

## Entities

### Task

Represents a single unit of work to be tracked.

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | `int` | Yes | Auto-inc | Unique identifier. Immutable once assigned. |
| `title` | `str` | Yes | - | Brief summary of the task. Cannot be empty. |
| `description` | `str` | No | "" | Detailed explanation of the task. |
| `completed` | `bool` | Yes | `False` | Status of the task. |

## State Management

### TaskManager

The in-memory container for application state.

**State Variables:**
- `tasks`: `Dict[int, Task]` - Storage mapping ID to Task instance.
- `_next_id`: `int` - Counter for generating unique IDs. Starts at 1.

**Invariants:**
- `id` must be unique across all active tasks.
- `_next_id` must always increase.
