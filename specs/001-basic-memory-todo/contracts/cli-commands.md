# CLI Command Contract

The application accepts commands via standard input (`stdin`). Commands and arguments are space-separated (or prompted interactively).

## Commands

### `add`
- **Trigger**: User types `add`
- **Prompts**:
    1. `Title: ` (Required, non-empty)
    2. `Description: ` (Optional)
- **Output Success**: `Task added with ID <id>.`
- **Output Error**: `Title cannot be empty.`

### `list` (or `view`)
- **Trigger**: User types `list` or `view`
- **Output**: Table or list format.
    ```text
    ID | [x] | Title                | Description
    ----------------------------------------------------
    1  | [ ] | Buy Milk             | 2%
    2  | [x] | Walk Dog             |
    ```
- **Empty State**: `No tasks found.`

### `update`
- **Trigger**: User types `update`
- **Prompts**:
    1. `ID: ` (Must exist)
    2. `New Title (leave blank to keep '<old_title>'): `
    3. `New Description (leave blank to keep '<old_desc>'): `
- **Output Success**: `Task <id> updated.`
- **Output Error**: `Task with ID <id> not found.`

### `delete`
- **Trigger**: User types `delete`
- **Prompts**:
    1. `ID: ` (Must exist)
- **Output Success**: `Task <id> deleted.`
- **Output Error**: `Task with ID <id> not found.`

### `complete`
- **Trigger**: User types `complete` (or `mark`)
- **Prompts**:
    1. `ID: ` (Must exist)
- **Output Success**: `Task <id> marked as complete.`
- **Output Error**: `Task with ID <id> not found.`

### `exit`
- **Trigger**: User types `exit`
- **Action**: Terminate application.
- **Output**: `Goodbye!`
