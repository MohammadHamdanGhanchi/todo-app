"""Task entity model for the todo application."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique identifier for the task (auto-assigned on creation).
        title: Short description of the task (required).
        description: Additional details about the task (optional).
        completed: Whether the task has been completed (default: False).
    """

    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
