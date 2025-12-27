# Internal API Contract

Defined in `src/todo.py`.

## Class `TaskManager`

### Methods

#### `add_task(title: str, description: str = "") -> Task`
- **Args**:
    - `title`: Non-empty string.
    - `description`: Optional string.
- **Returns**: The created `Task` object.
- **Raises**: `ValueError` if title is empty.

#### `get_task(task_id: int) -> Optional[Task]`
- **Args**: `task_id`.
- **Returns**: `Task` object if found, `None` otherwise.

#### `get_all_tasks() -> List[Task]`
- **Returns**: List of all `Task` objects (optionally sorted by ID).

#### `update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool`
- **Args**:
    - `task_id`: ID of task to update.
    - `title`: New title (if not None).
    - `description`: New description (if not None).
- **Returns**: `True` if updated, `False` if ID not found.

#### `delete_task(task_id: int) -> bool`
- **Returns**: `True` if deleted, `False` if ID not found.

#### `mark_complete(task_id: int) -> bool`
- **Returns**: `True` if found and updated, `False` if ID not found.
