"""Argument parser for the todo CLI application.

This module configures the argparse subcommands for all todo operations.
"""

import argparse
from typing import Callable, Any


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser with all subcommands.

    Returns:
        Configured ArgumentParser instance.
    """
    parser = argparse.ArgumentParser(
        prog="todo",
        description="A simple in-memory todo console application",
        epilog="Use 'todo COMMAND --help' for more information on a command.",
    )

    # Create subparsers for commands
    subparsers = parser.add_subparsers(
        dest="command",
        title="commands",
        description="Available commands",
        required=True,
    )

    # === ADD COMMAND ===
    add_parser = subparsers.add_parser(
        "add",
        help="Add a new task",
        description="Create a new task with a title and optional description.",
    )
    add_parser.add_argument(
        "title",
        help="Task title (required)",
    )
    add_parser.add_argument(
        "-d",
        "--description",
        help="Task description (optional)",
        default=None,
    )

    # === LIST COMMAND ===
    list_parser = subparsers.add_parser(
        "list",
        help="List all tasks",
        description="Display all tasks with their completion status.",
    )

    # === UPDATE COMMAND ===
    update_parser = subparsers.add_parser(
        "update",
        help="Update a task",
        description="Modify a task's title and/or description by ID.",
    )
    update_parser.add_argument(
        "id",
        type=int,
        help="Task ID to update",
    )
    update_parser.add_argument(
        "-t",
        "--title",
        help="New task title",
        default=None,
    )
    update_parser.add_argument(
        "-d",
        "--description",
        help="New task description",
        default=None,
    )

    # === DELETE COMMAND ===
    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete a task",
        description="Remove a task by its ID.",
    )
    delete_parser.add_argument(
        "id",
        type=int,
        help="Task ID to delete",
    )

    # === COMPLETE COMMAND ===
    complete_parser = subparsers.add_parser(
        "complete",
        help="Mark a task as complete",
        description="Set a task's completion status to done.",
    )
    complete_parser.add_argument(
        "id",
        type=int,
        help="Task ID to mark as complete",
    )

    # === INCOMPLETE COMMAND ===
    incomplete_parser = subparsers.add_parser(
        "incomplete",
        help="Mark a task as incomplete",
        description="Set a task's completion status to not done.",
    )
    incomplete_parser.add_argument(
        "id",
        type=int,
        help="Task ID to mark as incomplete",
    )

    return parser
