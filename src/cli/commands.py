"""CLI command handlers for the todo application.

This module implements the handler functions for each CLI command,
bridging user input to the TaskService business logic.
"""

from typing import Optional

from src.services.task_service import TaskService, TaskNotFoundError, EmptyTitleError


def handle_add(args: list[str], service: TaskService) -> int:
    """Handle the 'add' command.

    Creates a new task with the given title and optional description.

    Args:
        args: Command arguments (parsed by argparse).
        service: TaskService instance for business logic.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    try:
        task = service.add_task(args[0], args[1] if len(args) > 1 else None)
        print(f"Added task {task.id}: {task.title}")
        return 0
    except EmptyTitleError:
        print("Error: Task title cannot be empty")
        return 1


def handle_list(service: TaskService) -> int:
    """Handle the 'list' command.

    Displays all tasks with their completion status.

    Args:
        service: TaskService instance for business logic.

    Returns:
        Exit code (0 for success).
    """
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks found. Add a task to get started.")
        return 0

    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        if task.description:
            print(f"{task.id}. {status} {task.title} - {task.description}")
        else:
            print(f"{task.id}. {status} {task.title}")

    return 0


def handle_update(args: list[str], service: TaskService) -> int:
    """Handle the 'update' command.

    Updates a task's title and/or description by ID.

    Args:
        args: Command arguments (parsed by argparse).
        service: TaskService instance for business logic.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    try:
        task_id = int(args[0])
        title: Optional[str] = args[1] if len(args) > 1 and args[1] else None
        description: Optional[str] = args[2] if len(args) > 2 and args[2] else None

        # Check if at least one update field is provided
        if title is None and description is None:
            print("Error: Must specify --title or --description")
            return 1

        service.update_task(task_id, title, description)
        print(f"Updated task {task_id}")
        return 0
    except TaskNotFoundError:
        print(f"Error: Task with ID {args[0]} not found")
        return 1
    except EmptyTitleError:
        print("Error: Task title cannot be empty")
        return 1
    except ValueError:
        print(f"Error: Invalid task ID '{args[0]}'")
        return 1


def handle_delete(args: list[str], service: TaskService) -> int:
    """Handle the 'delete' command.

    Removes a task by its ID.

    Args:
        args: Command arguments (parsed by argparse).
        service: TaskService instance for business logic.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    try:
        task_id = int(args[0])
        service.delete_task(task_id)
        print(f"Deleted task {task_id}")
        return 0
    except TaskNotFoundError:
        print(f"Error: Task with ID {args[0]} not found")
        return 1
    except ValueError:
        print(f"Error: Invalid task ID '{args[0]}'")
        return 1


def handle_complete(args: list[str], service: TaskService) -> int:
    """Handle the 'complete' command.

    Marks a task as completed.

    Args:
        args: Command arguments (parsed by argparse).
        service: TaskService instance for business logic.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    try:
        task_id = int(args[0])
        service.mark_complete(task_id, complete=True)
        print(f"Marked task {task_id} as complete")
        return 0
    except TaskNotFoundError:
        print(f"Error: Task with ID {args[0]} not found")
        return 1
    except ValueError:
        print(f"Error: Invalid task ID '{args[0]}'")
        return 1


def handle_incomplete(args: list[str], service: TaskService) -> int:
    """Handle the 'incomplete' command.

    Marks a task as not completed.

    Args:
        args: Command arguments (parsed by argparse).
        service: TaskService instance for business logic.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    try:
        task_id = int(args[0])
        service.mark_complete(task_id, complete=False)
        print(f"Marked task {task_id} as incomplete")
        return 0
    except TaskNotFoundError:
        print(f"Error: Task with ID {args[0]} not found")
        return 1
    except ValueError:
        print(f"Error: Invalid task ID '{args[0]}'")
        return 1
