# Todo In-Memory Python Console App (Phase 1)

A basic command-line interface (CLI) application for managing tasks, running entirely in memory.

## Prerequisites

- Python 3.13+
- [uv](https://github.com/astral-sh/uv)

## Installation

1. Clone the repository.
2. Initialize environment:
   ```bash
   uv sync
   ```

## Usage

Run the application:

```bash
uv run src/main.py
```

### Commands

- **add**: Add a new task. Prompts for Title and Description.
- **list** (or **view**): View all tasks.
- **complete** (or **mark**): Mark a task as complete by ID.
- **update**: Update a task's title or description by ID.
- **delete**: Delete a task by ID.
- **exit**: Quit the application.

## Development

Run tests:

```bash
uv run pytest
```

Run linter:

```bash
uv run ruff check .
```
