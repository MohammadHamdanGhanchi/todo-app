---

description: "Task list for Phase I Todo In-Memory Console Application implementation"
---

# Tasks: Phase I – Todo In-Memory Console Application

**Input**: Design documents from `/specs/001-todo-in-memory-console/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md (required), contracts/cli-commands.md (required)
**Tests**: Manual validation only - no unit tests required per specification

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths assume single project structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create directory structure: src/, src/models/, src/services/, src/cli/, tests/, tests/unit/, tests/contract/
- [X] T002 Create pyproject.toml with Python 3.13+ requirement, project metadata, and package configuration
- [X] T003 [P] Create .gitignore for Python projects (exclude venv/, __pycache__/, .pyc files)
- [X] T004 [P] Create src/__init__.py to make src a Python package
- [X] T005 [P] Create src/models/__init__.py
- [X] T006 [P] Create src/services/__init__.py
- [X] T007 [P] Create src/cli/__init__.py
- [X] T008 [P] Create tests/__init__.py, tests/unit/__init__.py, tests/contract/__init__.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [X] T009 Create Task dataclass model in src/models/task.py with id, title, description, completed fields and type hints
- [X] T010 Implement TaskService class in src/services/task_service.py with in-memory task list and auto-incrementing ID counter
- [X] T011 [P] Implement TaskService.add_task() method with title validation (non-empty) and optional description
- [X] T012 [P] Implement TaskService.get_all_tasks() method returning list of Task objects
- [X] T013 [P] Implement TaskService.get_task() method for retrieving task by ID (returns None if not found)
- [X] T014 [P] Implement TaskService.update_task() method with title/description updates and validation
- [X] T015 [P] Implement TaskService.delete_task() method for removing task by ID
- [X] T016 [P] Implement TaskService.mark_complete() method for toggling completion status
- [X] T017 Add ValueError exceptions with descriptive messages for: invalid task ID, empty title

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Users can create tasks with a title (required) and optional description

**Independent Test**: Run `python -m src add "Test Task"` and verify task appears in list with correct data

### Implementation for User Story 1

- [X] T018 [US1] Create src/__main__.py with argparse entry point and subparsers configuration
- [X] T019 [US1] Create src/cli/parser.py with argument parser for 'add' subcommand (title required, --description optional)
- [X] T020 [US1] Create src/cli/commands.py with handle_add() function that invokes TaskService.add_task()
- [X] T021 [US1] Wire 'add' subcommand in parser to handle_add() function
- [X] T022 [US1] Add error handling in handle_add() to catch ValueError and print error message
- [X] T023 [US1] Test add command outputs success message: "Added task {id}: {title}"

**Checkpoint**: User Story 1 complete - can add tasks with title and optional description

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Users can see all tasks with clear status indicators ([X] or [ ])

**Independent Test**: Add multiple tasks, run `python -m src list`, verify all display with correct status

### Implementation for User Story 2

- [X] T024 [US2] Add 'list' subcommand to src/cli/parser.py
- [X] T025 [US2] Add handle_list() function in src/cli/commands.py
- [X] T026 [US2] Implement task display formatting with status indicators ([X] complete, [ ] incomplete)
- [X] T027 [US2] Display ID, title, and description (if present) for each task
- [X] T028 [US2] Handle empty list case: print "No tasks found. Add a task to get started."
- [X] T029 [US2] Connect 'list' subcommand to handle_list() function

**Checkpoint**: User Story 2 complete - can view all tasks with status indicators

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Users can modify task title and/or description by ID

**Independent Test**: Create task, run `python -m src update 1 --title "New Title"`, verify change in list

### Implementation for User Story 3

- [X] T030 [US3] Add 'update' subcommand to src/cli/parser.py with ID positional arg, --title and --description options
- [X] T031 [US3] Add handle_update() function in src/cli/commands.py
- [X] T032 [US3] Implement ID validation (must be positive integer, must exist)
- [X] T033 [US3] Validate that at least one of --title or --description is provided
- [X] T034 [US3] Add error handling for non-existent task ID and empty title
- [X] T035 [US3] Connect 'update' subcommand to handle_update() function
- [X] T036 [US3] Test output: "Updated task {id}"

**Checkpoint**: User Story 3 complete - can update tasks by ID

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Users can remove a task by ID

**Independent Test**: Create task, run `python -m src delete 1`, verify task no longer appears in list

### Implementation for User Story 4

- [X] T037 [US4] Add 'delete' subcommand to src/cli/parser.py with ID positional argument
- [X] T038 [US4] Add handle_delete() function in src/cli/commands.py
- [X] T039 [US4] Implement ID validation (must exist)
- [X] T040 [US4] Add error handling for non-existent task ID
- [X] T041 [US4] Connect 'delete' subcommand to handle_delete() function
- [X] T042 [US4] Test output: "Deleted task {id}"

**Checkpoint**: User Story 4 complete - can delete tasks by ID

---

## Phase 7: User Story 5 - Mark Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status by ID

**Independent Test**: Create task, run `python -m src complete 1`, verify [X] status, then `python -m src incomplete 1`, verify [ ] status

### Implementation for User Story 5

- [X] T043 [US5] Add 'complete' subcommand to src/cli/parser.py with ID positional argument
- [X] T044 [US5] Add 'incomplete' subcommand to src/cli/parser.py with ID positional argument
- [X] T045 [US5] Add handle_complete() function in src/cli/commands.py
- [X] T046 [US5] Add handle_incomplete() function in src/cli/commands.py
- [X] T047 [US5] Implement ID validation for both commands
- [X] T048 [US5] Add error handling for non-existent task ID
- [X] T049 [US5] Connect both subcommands to their handler functions
- [X] T050 [US5] Test complete output: "Marked task {id} as complete"
- [X] T051 [US5] Test incomplete output: "Marked task {id} as incomplete"

**Checkpoint**: User Story 5 complete - can toggle task completion status

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T052 [P] Add --help/-h flag support for all commands (built into argparse)
- [X] T053 [P] Add comprehensive help text for each subcommand
- [X] T054 Verify all error messages match contracts/cli-commands.md specification
- [X] T055 Verify all success messages match contracts/cli-commands.md specification
- [X] T056 Review code for clean code principles: meaningful names, single responsibility
- [X] T057 Verify all functions have type annotations
- [X] T058 Run all manual validation steps from plan.md "Testing & Validation Plan" section

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - User stories proceed sequentially in priority order (US1 → US2 → US3 → US4 → US5)
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Model (T009) before service methods (T010-T016)
- Service methods before CLI commands
- CLI commands before integration testing
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T001-T008)
- All Foundational tasks marked [P] can run in parallel (T010-T016)
- Once Foundational phase completes, user stories can proceed sequentially
- Polish tasks marked [P] can run in parallel (T052-T053)

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test add command independently
5. Demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Demo (Add feature!)
3. Add User Story 2 → Test independently → Demo (Add View feature!)
4. Add User Story 3 → Test independently → Demo (Add Update feature!)
5. Add User Story 4 → Test independently → Demo (Add Delete feature!)
6. Add User Story 5 → Test independently → Demo (Add Complete feature!)
7. Polish → Complete Phase I

### Sequential Execution Order

```
Phase 1 (Setup) → Phase 2 (Foundational) → Phase 3 (US1) → Phase 4 (US2) → Phase 5 (US3) → Phase 6 (US4) → Phase 7 (US5) → Phase 8 (Polish)
```

---

## Feature Coverage Summary

| User Story | Feature | Tasks | Acceptance Criteria |
|------------|---------|-------|---------------------|
| US1 | Add Task | T018-T023 | Add task with title (required) and description (optional) |
| US2 | View Tasks | T024-T029 | List all tasks with [X]/[ ] status indicators |
| US3 | Update Task | T030-T036 | Update title and/or description by ID |
| US4 | Delete Task | T037-T042 | Delete task by ID |
| US5 | Mark Complete | T043-T051 | Toggle completion status by ID |

### Functional Requirements Coverage

| Requirement | Covered By | Task(s) |
|-------------|------------|---------|
| FR-001: Create tasks with title/description | US1 | T019, T011 |
| FR-002: Unique ID assignment | Foundational | T010 |
| FR-003: View all tasks with status | US2 | T026-T027 |
| FR-004: Update by ID | US3 | T031-T033 |
| FR-005: Delete by ID | US4 | T038-T039 |
| FR-006: Mark complete/incomplete | US5 | T045-T046 |
| FR-007: Validate task IDs | All US | T013, T032, T039, T047 |
| FR-008: Validate non-empty titles | US1, US3 | T011, T033 |
| FR-009: Clear error messages | All US | T017, T022, T029, T034, T040, T048 |
| FR-010: Empty list message | US2 | T028 |

---

## Task Summary

| Phase | Description | Task Count |
|-------|-------------|------------|
| Phase 1 | Setup | 8 tasks |
| Phase 2 | Foundational | 9 tasks |
| Phase 3 | User Story 1 - Add Task | 6 tasks |
| Phase 4 | User Story 2 - View Tasks | 6 tasks |
| Phase 5 | User Story 3 - Update Task | 7 tasks |
| Phase 6 | User Story 4 - Delete Task | 6 tasks |
| Phase 7 | User Story 5 - Mark Complete | 9 tasks |
| Phase 8 | Polish | 7 tasks |
| **Total** | | **58 tasks** |

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- All tasks must be executed by Claude Code (no manual coding)
- Create PHR for each significant Claude Code invocation
- Verify completion against specification acceptance scenarios
