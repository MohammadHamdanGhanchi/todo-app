---
id: "001"
title: "create-todo-constitution"
stage: "constitution"
date: "2025-12-31"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "none"
branch: "master"
user: "Hamdan"
command: "/sp.constitution"
labels: ["constitution","todo-app","phase1"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - ".specify/memory/constitution.md"
tests:
  - "none"
---

## Prompt

/sp.constitution

Create a formal project constitution for the following project.

Project Name:
Phase I – Todo In-Memory Python Console Application

Objective:
Build a command-line based Todo application that stores tasks in memory. The purpose of this project is to evaluate spec-driven and agentic development using Claude Code and Spec-Kit Plus, not just the final code output.

Development Methodology (MANDATORY):
- Follow the Agentic Dev Stack workflow strictly:
  Spec → Plan → Task Breakdown → Implementation
- All code must be generated via Claude Code
- Manual coding by humans is strictly prohibited
- Development quality will be judged based on specs, prompts, iterations, and adherence to process

Scope:
- Phase I only (Basic Level)
- In-memory storage only (no files, no database)
- Console-based interaction only

Functional Requirements:
The constitution must enforce implementation of exactly these 5 basic features:
1. Add task (title required, description optional)
2. View all tasks with status indicators
3. Update task title and/or description by ID
4. Delete task by ID
5. Mark task as complete or incomplete

Technical Stack (STRICT):
- Python 3.13+
- UV for environment and dependency management
- Claude Code for implementation
- Spec-Kit Plus for specification lifecycle

Code Quality Rules:
- Clean code principles
- Proper Python project structure (no single-file scripts)
- Clear separation of concerns (models, services, CLI)
- Graceful error handling for invalid inputs

Repository Structure Requirements:
The constitution must mandate the following structure:

/
├── sp.constitution
├── README.md
├── CLAUDE.md
├── specs/
│   └── history/
│       └── all versioned specification files
└── src/
    └── Python source code

Documentation Rules:
- README.md must include setup and run instructions
- CLAUDE.md must define rules and boundaries for Claude Code usage

Platform Constraints:
- Windows users must use WSL 2
- Target environment: Ubuntu 22.04 in

## Response snapshot

Created project constitution at `.specify/memory/constitution.md` with 6 core principles:
- I. Agentic Development Workflow (mandatory Spec→Plan→Tasks→Implementation order)
- II. Code Generation Mandate (Claude Code only, no human coding)
- III. Phase I Scope Restrictions (no file/database persistence, no network APIs)
- IV. Functional Requirements (exactly 5 features: Add, View, Update, Delete, Mark Complete)
- V. Repository Structure (standardized directory layout)
- VI. Code Quality Standards (clean code, separation of concerns, type annotations)

## Outcome

- Impact: Established foundational governance document for Phase I Todo app
- Tests: none
- Files: .specify/memory/constitution.md
- Next prompts: /sp.spec (create feature specification)
- Reflection: Constitution successfully captures all mandatory requirements from user input including workflow, scope, functional requirements, tech stack, and code quality standards.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
