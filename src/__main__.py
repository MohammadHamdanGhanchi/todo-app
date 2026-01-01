"""Entry point for the todo CLI application.

This module sets up the argument parser, creates the task service,
and dispatches commands to the appropriate handlers.
"""

import sys
from typing import Any

from src.cli.parser import create_parser
from src.cli.commands import (
    handle_add,
    handle_list,
    handle_update,
    handle_delete,
    handle_complete,
    handle_incomplete,
)
from src.services.task_service import TaskService


def main() -> int:
    """Main entry point for the todo application.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    parser = create_parser()
    args: Any = parser.parse_args(sys.argv[1:] if len(sys.argv) > 1 else ["--help"])

    service = TaskService()

    if args.command == "add":
        return handle_add([args.title, args.description], service)
    elif args.command == "list":
        return handle_list(service)
    elif args.command == "update":
        return handle_update([str(args.id), args.title, args.description], service)
    elif args.command == "delete":
        return handle_delete([str(args.id)], service)
    elif args.command == "complete":
        return handle_complete([str(args.id)], service)
    elif args.command == "incomplete":
        return handle_incomplete([str(args.id)], service)
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
