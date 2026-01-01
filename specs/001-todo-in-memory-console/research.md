# Research: Phase I – Todo In-Memory Console Application

**Date**: 2025-12-31
**Feature**: 001-todo-in-memory-console
**Status**: Complete

## Research Questions

### Q1: Python Console App Structure Best Practices

**Decision**: Standard Python package structure with `__main__.py` entry point.

**Rationale**:
- Python 3.13+ supports implicit namespace packages
- Using `pyproject.toml` for project configuration (modern approach)
- `python -m src` invocation pattern works across platforms
- Clear separation of concerns (models/services/cli)

**Alternatives Considered**:
1. Single `__main__.py` - Rejected: Violates constitution Principle VI (no single-file scripts)
2. Submodule imports without package - Rejected: Less maintainable
3. Setup.py + src/ layout - Rejected: pyproject.toml is modern standard

### Q2: In-Memory Task Storage Pattern

**Decision**: Use Python list with auto-incrementing integer ID counter.

**Rationale**:
- Simple and efficient for Phase I scope
- ID assignment is predictable and user-friendly
- List iteration preserves insertion order for display
- No external dependencies required

**Alternatives Considered**:
1. Dictionary with UUID keys - Rejected: Less user-friendly for CLI
2. Custom linked list - Rejected: Over-engineered for Phase I
3. Database - Rejected: Constitution Principle III prohibits

### Q3: CLI Framework Selection

**Decision**: Use Python standard library `argparse` module.

**Rationale**:
- No external dependencies required
- Supports subcommands (add, list, update, delete, complete)
- Built-in help generation
- Type conversion and validation

**Alternatives Considered**:
1. Click - Rejected: External dependency not required
2. Typer - Rejected: External dependency not required
3. sys.argv manual parsing - Rejected: Error-prone, no subcommand support

### Q4: Error Handling Approach

**Decision**: Service layer raises ValueError with descriptive messages; CLI layer catches and displays.

**Rationale**:
- Separates concerns (business logic vs presentation)
- Testable error conditions
- Consistent error format across commands

**Alternatives Considered**:
1. Custom exception classes - Rejected: Over-engineered for Phase I
2. Return codes only - Rejected: Less user-friendly
3. Exceptions in CLI only - Rejected: Validation belongs in service

## Findings Summary

| Topic | Decision | Rationale |
|-------|----------|-----------|
| Project structure | pyproject.toml + src/ package | Modern Python, constitution compliance |
| Storage | List with auto-increment ID | Simple, predictable, user-friendly |
| CLI framework | argparse (stdlib) | No dependencies, subcommand support |
| Error handling | ValueError + CLI display | Separation of concerns, testable |
| Task model | Dataclass with type hints | Clean code, type safety |

## Dependencies

**External**: None required (using stdlib only)

**Standard Library Modules Used**:
- `argparse` - CLI argument parsing
- `dataclasses` - Task model definition
- `typing` - Type annotations
- `enum` - Optional: for status constants

## References

- [Python Packaging User Guide](https://packaging.python.org/)
- [argparse documentation](https://docs.python.org/3/library/argparse.html)
- [Python dataclasses](https://docs.python.org/3/library/dataclasses.html)
