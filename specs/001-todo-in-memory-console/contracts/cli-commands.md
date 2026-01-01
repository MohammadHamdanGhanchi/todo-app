# CLI Command Contracts: Phase I – Todo In-Memory Console Application

**Date**: 2025-12-31
**Feature**: 001-todo-in-memory-console

## Command Overview

The application uses a subcommand pattern with the following commands:
- `add` - Create a new task
- `list` - Display all tasks
- `update` - Modify an existing task
- `delete` - Remove a task
- `complete` - Mark a task as complete
- `incomplete` - Mark a task as incomplete

## Command Contracts

### Command: `add`

**Purpose**: Create a new task with title and optional description

**Synopsis**:
```
todo add TITLE [--description DESCRIPTION]
```

**Arguments**:
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `TITLE` | string | Yes | Task title (non-empty) |
| `--description` | string | No | Optional task description |

**Output**:
- On success: "Added task {id}: {title}"
- On error: "Error: {error message}" to stderr

**Examples**:
```bash
todo add "Buy groceries"
todo add "Call Mom" --description "Discuss weekend plans"
```

**Error Cases**:
| Condition | Error Message |
|-----------|---------------|
| Empty title (whitespace only) | "Error: Task title cannot be empty" |

---

### Command: `list`

**Purpose**: Display all tasks with their status

**Synopsis**:
```
todo list
```

**Output Format**:
```
{id}. [{status}] {title}{ - description}
```

Where:
- `{id}` is the task ID
- `{status}` is `[X]` for complete or `[ ]` for incomplete
- `{title}` is the task title
- `{ - description}` is omitted if description is None

**Examples**:
```
1. [ ] Buy groceries
2. [X] Call Mom - Discuss weekend plans
```

**Empty State**:
When no tasks exist: "No tasks found. Add a task to get started."

---

### Command: `update`

**Purpose**: Modify an existing task's title and/or description

**Synopsis**:
```
todo update ID [--title TITLE] [--description DESCRIPTION]
```

**Arguments**:
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `ID` | integer | Yes | Task ID to update |
| `--title` | string | No | New task title |
| `--description` | string | No | New task description |

**Note**: At least one of `--title` or `--description` must be provided.

**Output**:
- On success: "Updated task {id}"
- On error: "Error: {error message}" to stderr

**Examples**:
```bash
todo update 1 --title "Buy organic groceries"
todo update 1 --description "Get from Trader Joe's"
todo update 1 --title "New title" --description "New description"
```

**Error Cases**:
| Condition | Error Message |
|-----------|---------------|
| Task ID not found | "Error: Task with ID {id} not found" |
| Empty title | "Error: Task title cannot be empty" |
| Neither --title nor --description provided | "Error: Must specify --title or --description" |

---

### Command: `delete`

**Purpose**: Remove a task from the list

**Synopsis**:
```
todo delete ID
```

**Arguments**:
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `ID` | integer | Yes | Task ID to delete |

**Output**:
- On success: "Deleted task {id}"
- On error: "Error: {error message}" to stderr

**Examples**:
```bash
todo delete 1
```

**Error Cases**:
| Condition | Error Message |
|-----------|---------------|
| Task ID not found | "Error: Task with ID {id} not found" |

---

### Command: `complete`

**Purpose**: Mark a task as completed

**Synopsis**:
```
todo complete ID
```

**Arguments**:
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `ID` | integer | Yes | Task ID to mark complete |

**Output**:
- On success: "Marked task {id} as complete"
- On error: "Error: {error message}" to stderr

**Examples**:
```bash
todo complete 1
```

**Error Cases**:
| Condition | Error Message |
|-----------|---------------|
| Task ID not found | "Error: Task with ID {id} not found" |

---

### Command: `incomplete`

**Purpose**: Mark a task as incomplete (reopen)

**Synopsis**:
```
todo incomplete ID
```

**Arguments**:
| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `ID` | integer | Yes | Task ID to mark incomplete |

**Output**:
- On success: "Marked task {id} as incomplete"
- On error: "Error: {error message}" to stderr

**Examples**:
```bash
todo incomplete 1
```

**Error Cases**:
| Condition | Error Message |
|-----------|---------------|
| Task ID not found | "Error: Task with ID {id} not found" |

---

### Global Options

| Option | Description |
|--------|-------------|
| `--help`, `-h` | Show help message and exit |
| `--version` | Show version information and exit |

## Input Validation Rules

1. **Task ID** must be a positive integer (>= 1)
2. **Title** must be non-empty after stripping whitespace
3. **Description** can be any string or None

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Error (invalid input, task not found, etc.) |
| 2 | Usage error (missing required arguments) |
