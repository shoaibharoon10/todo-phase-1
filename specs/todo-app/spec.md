# Specification: Todo CLI App (In-Memory)

## Overview
A lightweight, high-performance CLI application for managing tasks, built with Python 3.13 and the Rich library. This phase focuses on in-memory storage to establish core business logic and TUI patterns.

## User Stories
- **Add Task**: As a user, I want to add a task with a title and description.
- **List Tasks**: As a user, I want to see all my tasks with their status (Pending/Completed).
- **Update Task**: As a user, I want to modify the title or description of an existing task.
- **Delete Task**: As a user, I want to remove a task using its unique ID.
- **Mark Complete**: As a user, I want to mark a task as completed.

## Functional Requirements
- **FR1: Unique Identification**: Every task must be assigned a unique integer ID.
- **FR2: Data Fields**: Tasks must store: ID, Title, Description, Status (Boolean), and Created At (Timestamp).
- **FR3: In-Memory Storage**: All data is stored in memory and reset on application restart.
- **FR4: Rich TUI**: Use the `Rich` library for tables, panels, and status indicators.
- **FR5: CLI Commands**:
  - `add <title> <description>`
  - `list`
  - `update <id> [--title <new_title>] [--desc <new_desc>]`
  - `delete <id>`
  - `complete <id>`

## Non-Functional Requirements
- **NFR1: Performance**: Command execution should be near-instantaneous.
- **NFR2: Error Handling**: Friendly error messages for invalid IDs or missing arguments.
- **NFR3: Code Quality**: PEP 8 compliance and type hints throughout.

## Constraints
- Python 3.13+ only.
- No external database or file storage in Phase I.
- Use `uv` for dependency management.

## Acceptance Criteria
- [ ] `add` command creates a task and displays confirmation.
- [ ] `list` command shows a formatted table of all tasks.
- [ ] `update` command modifies task details and confirms.
- [ ] `delete` command removes the task by ID.
- [ ] `complete` command changes status to 'Completed'.
- [ ] Attempting to access non-existent IDs yields a clear error message.
