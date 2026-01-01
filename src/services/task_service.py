"""Task service for managing todo tasks with file persistence.

This module provides the business logic for task CRUD operations,
validation, and state management. Tasks are saved to a JSON file
so they persist between application sessions.
"""

import json
import os
from pathlib import Path
from typing import Optional

from src.models.task import Task

# File path for task storage
TASKS_FILE = Path("tasks.json")


class TaskNotFoundError(ValueError):
    """Raised when a task ID is not found."""

    def __init__(self, task_id: int) -> None:
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class EmptyTitleError(ValueError):
    """Raised when a task title is empty or whitespace only."""

    def __init__(self) -> None:
        super().__init__("Task title cannot be empty")


def _task_to_dict(task: Task) -> dict:
    """Convert a Task to a dictionary for JSON serialization."""
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed,
    }


def _dict_to_task(data: dict) -> Task:
    """Convert a dictionary to a Task."""
    return Task(
        id=data["id"],
        title=data["title"],
        description=data.get("description"),
        completed=data.get("completed", False),
    )


class TaskService:
    """Service for managing todo tasks with file persistence.

    Provides CRUD operations for tasks with JSON file storage.
    Task IDs are auto-incremented starting from 1.

    Attributes:
        _tasks: List of all tasks.
        _next_id: Counter for the next auto-generated task ID.
        _storage_file: Path to the JSON file for persistence.
    """

    def __init__(self, storage_file: Path = TASKS_FILE) -> None:
        """Initialize the task service and load tasks from file."""
        self._storage_file = storage_file
        self._tasks: list[Task] = []
        self._next_id: int = 1
        self._load_tasks()

    def _load_tasks(self) -> None:
        """Load tasks from the JSON storage file."""
        if self._storage_file.exists():
            try:
                with open(self._storage_file, "r") as f:
                    data = json.load(f)
                    self._tasks = [_dict_to_task(t) for t in data]
                    if self._tasks:
                        self._next_id = max(t.id for t in self._tasks) + 1
                    else:
                        self._next_id = 1
            except (json.JSONDecodeError, KeyError, TypeError):
                # If file is corrupted, start fresh
                self._tasks = []
                self._next_id = 1

    def _save_tasks(self) -> None:
        """Save tasks to the JSON storage file."""
        with open(self._storage_file, "w") as f:
            json.dump([_task_to_dict(t) for t in self._tasks], f, indent=2)

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """Create a new task with the given title and optional description.

        Args:
            title: The task title (required, must be non-empty).
            description: Optional additional details about the task.

        Returns:
            The newly created Task instance.

        Raises:
            EmptyTitleError: If title is empty or whitespace only.
        """
        stripped_title = title.strip()
        if not stripped_title:
            raise EmptyTitleError()

        task = Task(
            id=self._next_id,
            title=stripped_title,
            description=description.strip() if description else None,
            completed=False,
        )
        self._tasks.append(task)
        self._next_id += 1
        self._save_tasks()
        return task

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks in creation order.
        """
        return list(self._tasks)

    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The Task if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
    ) -> Task:
        """Update an existing task's title and/or description.

        Args:
            task_id: The unique identifier of the task to update.
            title: New title for the task (optional).
            description: New description for the task (optional).

        Returns:
            The updated Task instance.

        Raises:
            TaskNotFoundError: If task_id does not exist.
            EmptyTitleError: If title is provided but empty or whitespace only.
        """
        task = self.get_task(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        if title is not None:
            stripped_title = title.strip()
            if not stripped_title:
                raise EmptyTitleError()
            task.title = stripped_title

        if description is not None:
            task.description = description.strip() if description.strip() else None

        self._save_tasks()
        return task

    def delete_task(self, task_id: int) -> None:
        """Delete a task by its ID.

        Args:
            task_id: The unique identifier of the task to delete.

        Raises:
            TaskNotFoundError: If task_id does not exist.
        """
        task = self.get_task(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        self._tasks.remove(task)
        self._save_tasks()

    def mark_complete(self, task_id: int, complete: bool = True) -> Task:
        """Toggle the completion status of a task.

        Args:
            task_id: The unique identifier of the task.
            complete: True to mark as complete, False to mark as incomplete.

        Returns:
            The updated Task instance.

        Raises:
            TaskNotFoundError: If task_id does not exist.
        """
        task = self.get_task(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        task.completed = complete
        self._save_tasks()
        return task
