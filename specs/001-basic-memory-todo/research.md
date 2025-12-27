# Research & Decisions: Basic Memory Todo App

**Feature**: `001-basic-memory-todo`
**Date**: 2025-12-28

## Decisions

### 1. Technology Stack
- **Decision**: Python 3.13+ with `uv` for management.
- **Rationale**: Constitution mandate. Python 3.13 provides modern features and performance. `uv` is the mandated project manager.
- **Alternatives Considered**: `poetry`, `pipenv` (rejected per Constitution).

### 2. Storage Mechanism
- **Decision**: In-memory `list` of dictionaries.
- **Rationale**: Phase 1 constraints explicitly forbid persistence. A list is sufficient for sequential scanning and small dataset (Basic Level).
- **Alternatives Considered**:
    - `sqlite3` (:memory:): Overkill for Phase 1, adds SQL complexity.
    - Global dictionary: Efficient lookup by ID, but list is simpler for "view all" if ordering matters. *Refinement*: A dictionary `{id: task}` is actually better for Update/Delete/Complete (O(1) vs O(n)), while View All can just iterate values.
    - **Final Choice**: Dictionary `{id: Task}` for storage, with a separate counter for ID generation.

### 3. Application Structure
- **Decision**:
    - `src/main.py`: Entry point, input loop, high-level error handling.
    - `src/todo.py`: Business logic (Task class/dataclass, TaskManager class).
- **Rationale**: Separates concern between UI (Console) and Logic (State management). Complies with NFR-003.

### 4. User Interface
- **Decision**: Text-based menu loop (Read-Eval-Print Loop).
- **Rationale**: Simple, meets FR-001 "menu-driven console interface".
- **Pattern**:
    ```python
    while True:
        cmd = input("> ").strip().lower()
        if cmd == "exit": break
        # ... handle others
    ```

## Resolved Clarifications
- No external clarifications were needed as constraints are strict (Phase 1, In-Memory, Console).
