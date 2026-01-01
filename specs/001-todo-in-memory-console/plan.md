# Implementation Plan: Phase I – Todo In-Memory Console Application

**Branch**: `001-todo-in-memory-console` | **Date**: 2025-12-31 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-todo-in-memory-console/spec.md`

## Summary

Build a command-line todo application that stores tasks entirely in memory using Python 3.13+. The application supports five basic features: add task, view tasks, update task, delete task, and mark task complete/incomplete. All code must be generated via Claude Code following the Agentic Dev Stack workflow: Specification → Plan → Task Breakdown → Implementation.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: argparse (stdlib), typing (stdlib) - minimal external dependencies
**Storage**: In-memory (Python list/dict) - no external storage
**Testing**: Manual validation per feature; unit tests optional per spec
**Target Platform**: Ubuntu 22.04 (via WSL 2 for Windows)
**Project Type**: Single project (console application)
**Performance Goals**: Sub-5-second response for all operations (SC-001)
**Constraints**: No file storage, no database, no network APIs, no GUI frameworks
**Scale/Scope**: Single user, single session, in-memory only

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Agentic Development Workflow | PASS | Plan follows Spec→Plan→Tasks→Implementation order |
| II. Code Generation Mandate | PASS | All code will be generated via Claude Code |
| III. Phase I Scope Restrictions | PASS | In-memory only, no files/databases/networking |
| IV. Functional Requirements | PASS | Exactly 5 features defined in spec |
| V. Repository Structure | PASS | Using src/ with models/, services/, cli/ |
| VI. Code Quality Standards | PASS | Clean code, separation of concerns enforced |

**Result**: All gates pass. No violations requiring justification.

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-in-memory-console/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
│   └── cli-commands.md
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py          # Task entity definition
├── services/
│   └── task_service.py  # Business logic for task operations
├── cli/
│   ├── parser.py        # Argument parser configuration
│   └── commands.py      # CLI command implementations
└── __main__.py          # Application entry point

tests/
├── contract/
│   └── test_cli_contracts.py  # CLI contract validation tests
└── unit/
    └── test_task_service.py   # Task service unit tests
```

**Structure Decision**: Single project with clear separation of concerns. Models contain data structures, services contain business logic, CLI handles presentation. This aligns with constitution Principle VI (Code Quality Standards).

## Architecture Overview

### Module Structure

The application follows a three-layer architecture:

1. **Model Layer** (`src/models/task.py`): Pure data representation. The Task class defines the task entity with ID, title, description, and completed status. No business logic here.

2. **Service Layer** (`src/services/task_service.py`): Business logic and state management. Handles task CRUD operations, ID generation, validation, and error handling. Manages the in-memory task collection.

3. **CLI Layer** (`src/cli/`): Presentation layer. Parses user input, invokes service layer, formats output. No business logic.

### Data Flow

```
User Input (CLI)
    ↓
Parser validates arguments
    ↓
Command handler invokes Service
    ↓
Service performs business logic
    ↓
Service returns result/error
    ↓
CLI formats output
    ↓
User sees result
```

### Component Responsibilities

| Component | Responsibility | Dependencies |
|-----------|---------------|--------------|
| Task (model) | Data structure, type hints | None |
| TaskService | CRUD operations, validation, state | Task model |
| CLI Parser | Argument parsing, help text | argparse |
| CLI Commands | Input→service→output flow | TaskService |

## Component Breakdown

### Task Model (`src/models/task.py`)

**Responsibilities**:
- Define Task dataclass with id, title, description, completed fields
- Provide type annotations for all fields
- Ensure immutability where appropriate

**Fields**:
- `id: int` - Unique identifier, auto-assigned on creation
- `title: str` - Required task title
- `description: str | None` - Optional description (None if not provided)
- `completed: bool` - Completion status, defaults to False

### Task Service (`src/services/task_service.py`)

**Responsibilities**:
- Manage in-memory task collection (Python list)
- Generate unique task IDs (auto-incrementing counter)
- Validate task IDs exist before operations
- Validate titles are non-empty
- Provide CRUD operations for tasks
- Raise descriptive exceptions for error cases

**Public Methods**:
- `add_task(title: str, description: str | None) -> Task`
- `get_all_tasks() -> list[Task]`
- `get_task(task_id: int) -> Task | None`
- `update_task(task_id: int, title: str | None, description: str | None) -> Task`
- `delete_task(task_id: int) -> None`
- `mark_complete(task_id: int, complete: bool) -> Task`

### CLI Layer

**parser.py**: Configures argparse with subcommands (add, list, update, delete, complete, incomplete)

**commands.py**: Implements each command handler:
- `handle_add(args)` - Calls service.add_task()
- `handle_list(args)` - Calls service.get_all_tasks()
- `handle_update(args)` - Calls service.update_task()
- `handle_delete(args)` - Calls service.delete_task()
- `handle_complete(args)` - Calls service.mark_complete()

## Task Execution Strategy

### Execution Phases

**Phase 1: Foundation (Blocking)**
All subsequent tasks depend on foundation completion.

1. Create project structure (src/, src/models/, src/services/, src/cli/, tests/)
2. Initialize pyproject.toml with Python 3.13 requirement
3. Create Task model dataclass in src/models/task.py
4. Create TaskService with in-memory storage in src/services/task_service.py

**Phase 2: Add Task Feature (P1)**
5. Implement add CLI command in src/cli/parser.py and src/cli/commands.py

**Phase 3: View Tasks Feature (P1)**
6. Implement list CLI command

**Phase 4: Update Task Feature (P2)**
7. Implement update CLI command

**Phase 5: Delete Task Feature (P2)**
8. Implement delete CLI command

**Phase 6: Mark Complete Feature (P2)**
9. Implement complete/incomplete CLI commands

**Phase 7: Polish**
10. Add error handling and validation
11. Create README.md with setup instructions
12. Update CLAUDE.md if needed

### Task Mapping

| Task | Feature | FR Mapping | File(s) |
|------|---------|------------|---------|
| Create project structure | Foundation | - | directory structure |
| Initialize pyproject.toml | Foundation | - | pyproject.toml |
| Create Task model | Foundation | FR-001, FR-002 | src/models/task.py |
| Create TaskService | Foundation | FR-001 to FR-010 | src/services/task_service.py |
| Implement add command | Add Task | FR-001, FR-002, FR-008, FR-009 | src/cli/*.py |
| Implement list command | View Tasks | FR-003, FR-007, FR-010 | src/cli/*.py |
| Implement update command | Update Task | FR-004, FR-007, FR-008, FR-009 | src/cli/*.py |
| Implement delete command | Delete Task | FR-005, FR-007, FR-009 | src/cli/*.py |
| Implement complete commands | Mark Complete | FR-006, FR-007, FR-009 | src/cli/*.py |
| Error handling polish | All | FR-009 | All CLI files |

## Specification Traceability

### Functional Requirements Mapping

| Requirement | Component | Task |
|-------------|-----------|------|
| FR-001: Create tasks with title/description | TaskService, CLI | Foundation, Add |
| FR-002: Unique ID assignment | TaskService | Foundation |
| FR-003: View all tasks with status | TaskService, CLI | View |
| FR-004: Update title/description by ID | TaskService, CLI | Update |
| FR-005: Delete task by ID | TaskService, CLI | Delete |
| FR-006: Mark complete/incomplete by ID | TaskService, CLI | Complete |
| FR-007: Validate task IDs | TaskService | All feature tasks |
| FR-008: Validate non-empty titles | TaskService | Add, Update |
| FR-009: Clear error messages | CLI, TaskService | All feature tasks |
| FR-010: Empty list message | CLI | View |

### Success Criteria Mapping

| Criterion | Verification Method |
|-----------|---------------------|
| SC-001: <5 second add | Manual timing test |
| SC-002: Accurate status display | Manual verification |
| SC-003: Immediate update reflection | Manual verification |
| SC-004: Deletion removes from list | Manual verification |
| SC-005: Status toggle works | Manual verification |
| SC-006: Error messages are helpful | Manual verification |
| SC-007: 100% success rate | Manual test suite |

## Error Handling & Validation Strategy

### Validation Layers

**Service Layer Validation**:
- Task ID existence check before operations
- Title non-empty validation (strip whitespace)
- Type annotation enforcement

**CLI Layer Validation**:
- Argument parser ensures required fields present
- Type conversion for numeric IDs
- Descriptive error messages

### Error Messages

| Scenario | Error Message |
|----------|---------------|
| Invalid task ID | "Error: Task with ID {id} not found" |
| Empty title | "Error: Task title cannot be empty" |
| Delete non-existent task | "Error: Task with ID {id} not found" |
| Update non-existent task | "Error: Task with ID {id} not found" |
| Complete non-existent task | "Error: Task with ID {id} not found" |
| Empty task list | "No tasks found. Add a task to get started." |

### Exception Handling

- Service layer raises ValueError for validation failures
- CLI layer catches ValueError and prints error messages
- No unhandled exceptions in normal operation

## Testing & Validation Plan

### Manual Validation Steps

**Add Task**:
1. Run `python -m src add "Buy groceries"`
2. Verify task appears with ID 1
3. Run `python -m src add "Call Mom" --description "Discuss weekend"`
4. Verify second task appears with ID 2
5. Run `python -m src add ""`
6. Verify error message displayed

**View Tasks**:
1. Run `python -m src list`
2. Verify both tasks display with [ ] or [X] status indicators
3. Verify ID, title, description shown correctly
4. Run `python -m src list` with no tasks
5. Verify empty list message

**Update Task**:
1. Run `python -m src update 1 --title "Buy organic groceries"`
2. Run `python -m src list`
3. Verify title updated
4. Run `python -m src update 999 --title "Test"`
5. Verify error message

**Delete Task**:
1. Run `python -m src delete 1`
2. Run `python -m src list`
3. Verify task 1 removed, task 2 remains
4. Run `python -m src delete 999`
5. Verify error message

**Mark Complete**:
1. Run `python -m src complete 2`
2. Run `python -m src list`
3. Verify task 2 shows [X] status
4. Run `python -m src incomplete 2`
5. Run `python -m src list`
6. Verify task 2 shows [ ] status

### Acceptance Checks

From specification acceptance scenarios:
- [ ] US1-Scenario 1: Add task appears in list
- [ ] US1-Scenario 2: Task with description created correctly
- [ ] US1-Scenario 3: Empty title rejected
- [ ] US1-Scenario 4: Description optional
- [ ] US2-Scenario 1: Task displays ID, title, description, status
- [ ] US2-Scenario 2: Empty list message
- [ ] US2-Scenario 3: Status indicators visible
- [ ] US3-Scenario 1-2: Update works for title/description
- [ ] US3-Scenario 4: Invalid ID rejected
- [ ] US4-Scenario 1: Delete removes task
- [ ] US4-Scenario 3: Invalid delete rejected
- [ ] US5-Scenario 1-2: Complete/incomplete toggle works
- [ ] US5-Scenario 5: Invalid ID rejected

## Risks & Constraints

### Identified Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Scope creep (adding persistence) | Low | High | Constitution Principle III explicitly prohibits |
| Manual coding bypassing Claude Code | Low | High | Principle II enforced via PHR tracking |
| Invalid IDs causing crashes | Medium | Medium | Service layer validation required |
| Memory exhaustion from many tasks | Low | Low | Console app, reasonable limits expected |
| Windows line endings in repository | Medium | Low | .gitattributes or editor config |

### Constraints Summary

- **Scope**: Phase I only (5 features, in-memory, console)
- **Technology**: Python 3.13+, UV, Claude Code
- **Architecture**: Models-Services-CLI separation
- **Quality**: Type hints, clean code, error handling
- **Documentation**: README.md, CLAUDE.md required

## Complexity Tracking

> No Constitution Check violations requiring justification. All principles satisfied.

## Next Steps

1. Run `/sp.tasks` to generate detailed task list
2. Execute tasks in order defined by tasks.md
3. Create PHR for each significant Claude Code invocation
4. Validate each feature against acceptance criteria
5. Update README.md with setup and run instructions
