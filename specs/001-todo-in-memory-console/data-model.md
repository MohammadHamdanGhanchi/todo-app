# Data Model: Phase I – Todo In-Memory Console Application

**Date**: 2025-12-31
**Feature**: 001-todo-in-memory-console

## Task Entity

### Definition

The Task entity represents a single todo item in the system.

### Fields

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | `int` | Yes | Auto-assigned | Unique identifier, 1-indexed, auto-incrementing |
| `title` | `str` | Yes | N/A | Short description of the task |
| `description` | `str \| None` | No | `None` | Additional details about the task |
| `completed` | `bool` | No | `False` | Completion status flag |

### Constraints

- `id` must be unique across all tasks
- `id` must be a positive integer (>= 1)
- `title` must be non-empty after stripping whitespace
- `description` can be `None` or any string

### State Transitions

```
[Created: completed=False]
        ↓ (mark_complete)
[Completed: completed=True]
        ↓ (mark_incomplete)
[Created: completed=False]
```

No other state transitions exist in Phase I.

## Service State

### TaskCollection

The service maintains in-memory state:

| State | Type | Description |
|-------|------|-------------|
| `_tasks` | `list[Task]` | List of all tasks, order reflects creation |
| `_next_id` | `int` | Counter for next auto-generated ID, starts at 1 |

### Invariants

1. `_tasks` always contains valid Task instances
2. Each Task in `_tasks` has a unique `id`
3. `_next_id` equals `max(task.id for task in _tasks) + 1` when `_tasks` is non-empty
4. `_next_id` equals 1 when `_tasks` is empty

### Validation Rules

From specification requirements:

| Rule | Enforcement Point | Error Message |
|------|-------------------|---------------|
| Task ID must exist | Service layer | "Task with ID {id} not found" |
| Title must be non-empty | Service layer | "Task title cannot be empty" |

## Type Hints

All Python code MUST use type hints:

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
```

## Serialization

For Phase I, no serialization is required (in-memory only).

If future phases need serialization, consider:
- JSON for file persistence
- Protocol buffers for network transport
- SQLAlchemy models for database

These are out of scope for Phase I per Constitution Principle III.
