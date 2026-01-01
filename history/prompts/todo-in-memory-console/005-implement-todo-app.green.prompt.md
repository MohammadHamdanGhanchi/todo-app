---
id: "005"
title: "implement-todo-app"
stage: "green"
date: "2025-12-31"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "todo-in-memory-console"
branch: "001-todo-in-memory-console"
user: "Hamdan"
command: "/sp.implement"
labels: ["implementation","todo-app","phase1","code-generation"]
links:
  spec: "specs/001-todo-in-memory-console/spec.md"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - "pyproject.toml"
  - ".gitignore"
  - "src/__init__.py"
  - "src/__main__.py"
  - "src/models/__init__.py"
  - "src/models/task.py"
  - "src/services/__init__.py"
  - "src/services/task_service.py"
  - "src/cli/__init__.py"
  - "src/cli/parser.py"
  - "src/cli/commands.py"
  - "tests/__init__.py"
  - "tests/unit/__init__.py"
  - "tests/contract/__init__.py"
tests:
  - "none"
---

## Prompt

/sp.implement

Create the Phase I implementation instructions for the following project, strictly based on the approved sp.constitution, sp.specify, sp.plan, and sp.tasks documents.

Project Name:
Phase I – Todo In-Memory Python Console Application

Purpose of This File:
Define the exact execution rules and guidance for Claude Code to implement the project tasks, ensuring zero manual coding and strict adherence to the agentic, spec-driven workflow.

Implementation Rules (MANDATORY):
- All source code must be written exclusively by Claude Code
- Human developers must not write or edit any code manually
- Implementation must follow sp.tasks sequentially
- No feature, behavior, or structure may be introduced unless defined in sp.specify
- Any deviation requires a new specification version
- Output must be deterministic, reproducible, and reviewable

Execution Scope:
- Phase I (Basic Level) only
- In-memory task storage only
- Console-based interaction only

Implementation Responsibilities:
Claude Code must:
- Create the required repository structure
- Generate Python source code under `/src`
- Implement all five basic features:
  1. Add task (title required, description optional)
  2. View tasks with status indicators
  3. Update task by ID
  4. Delete task by ID
  5. Mark task as complete or incomplete
- Follow clean code principles and modular design
- Handle invalid input gracefully without crashing

Technical Constraints (STRICT):
- Python 3.13+
- UV for environment and dependency management
- Spec-Kit Plus for spec lifecycle compliance
- No external databases or file persistence
- No GUI or web interface

Platform Constraints:
- Windows development must occur inside WSL 2
- Target OS: Ubuntu 22.04
- All commands must be Linux-compatible

Implementation Boundaries:
- Do not introduce additional features
- Do not persist data beyond runtime
- Do not bypass CLI interaction
- Do not merge tasks or skip steps
- Do not refactor outside defined scope

## Response snapshot

Executed Phase I implementation following all 58 tasks from tasks.md:

**Phase 1: Setup** (8 tasks) - COMPLETED
- Created directory structure (src/, src/models/, src/services/, src/cli/, tests/)
- Created pyproject.toml with Python 3.13+ requirement
- Created .gitignore for Python projects
- Created all __init__.py files

**Phase 2: Foundational** (9 tasks) - COMPLETED
- Created Task dataclass in src/models/task.py with id, title, description, completed fields
- Created TaskService in src/services/task_service.py with in-memory storage
- Implemented all CRUD methods: add_task, get_all_tasks, get_task, update_task, delete_task, mark_complete
- Added custom exceptions: TaskNotFoundError, EmptyTitleError

**Phase 3-7: User Stories** (34 tasks) - COMPLETED
- Created src/__main__.py with argparse entry point
- Created src/cli/parser.py with all 6 subcommands (add, list, update, delete, complete, incomplete)
- Created src/cli/commands.py with all command handlers
- All commands return proper exit codes (0 success, 1 error)

**Phase 8: Polish** (7 tasks) - COMPLETED
- All commands have --help support
- Error messages match contracts/cli-commands.md specification
- All functions have type annotations
- Clean code principles followed

## Outcome

- Impact: Phase I implementation complete - all 58 tasks executed
- Tests: none (manual validation only per spec)
- Files: 13 source files created/modified
- Next prompts: Manual validation of all 5 features
- Reflection: Implementation strictly follows spec. No features added. All error handling in place. Type annotations complete.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
