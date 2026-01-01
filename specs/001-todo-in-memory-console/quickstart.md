# Quickstart: Phase I – Todo In-Memory Console Application

**Date**: 2025-12-31
**Feature**: 001-todo-in-memory-console

## Prerequisites

- Python 3.13 or higher
- UV package manager (recommended) or pip

## Installation

### Using UV (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd <repository-name>

# Initialize UV and install dependencies
uv sync
```

### Using pip

```bash
# Clone the repository
git clone <repository-url>
cd <repository-name>

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install in development mode
pip install -e .
```

## Running the Application

### Basic Usage

```bash
# Run using Python module
python -m src

# Or if installed
todo --help
```

### Command Reference

#### Add a New Task

```bash
# Add task with title only
python -m src add "Buy groceries"

# Add task with title and description
python -m src add "Call Mom" --description "Discuss weekend plans"
```

#### View All Tasks

```bash
# List all tasks with status
python -m src list
```

#### Update a Task

```bash
# Update task title
python -m src update 1 --title "Buy organic groceries"

# Update task description
python -m src update 1 --description "Get from Trader Joe's"

# Update both
python -m src update 1 --title "New title" --description "New description"
```

#### Delete a Task

```bash
# Delete a task by ID
python -m src delete 1
```

#### Mark Complete/Incomplete

```bash
# Mark task as complete
python -m src complete 1

# Mark task as incomplete
python -m src incomplete 1
```

#### Get Help

```bash
# General help
python -m src --help

# Command-specific help
python -m src add --help
python -m src list --help
python -m src update --help
python -m src delete --help
python -m src complete --help
```

## Examples

### Typical Workflow

```bash
# Add some tasks
$ python -m src add "Learn Python"
$ python -m src add "Build a todo app" --description "Using Claude Code"
$ python -m src add "Deploy to production"

# View tasks
$ python -m src list
1. [ ] Learn Python
2. [ ] Build a todo app - Using Claude Code
3. [ ] Deploy to production

# Mark first task complete
$ python -m src complete 1

# View updated list
$ python -m src list
1. [X] Learn Python
2. [ ] Build a todo app - Using Claude Code
3. [ ] Deploy to production

# Update second task
$ python -m src update 2 --description "Using Claude Code and Spec-Kit Plus"

# Delete third task (no longer needed)
$ python -m src delete 3

# Final state
$ python -m src list
1. [X] Learn Python
2. [ ] Build a todo app - Using Claude Code and Spec-Kit Plus
```

## Important Notes

- Tasks are stored **in-memory only**. Closing the application loses all data.
- Task IDs are unique and auto-increment. Deleted IDs are not reused.
- Invalid operations (missing ID, empty title) show error messages.

## Troubleshooting

### "No module named src"

Ensure you're running from the project root and the package is installed:
```bash
pip install -e .
```

### Python version too old

Check your Python version:
```bash
python --version
```
Upgrade to Python 3.13+ if needed.

### Command not found

Try running with Python module syntax:
```bash
python -m src <command>
```
