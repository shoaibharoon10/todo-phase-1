# Tasks: Todo CLI App Implementation

## Task Group 1: Environment Setup
- [ ] **Task 1.1: Initialize Python Project**
  - Use `uv init`.
  - Add dependencies: `typer`, `rich`, `pytest`.
  - Update `pyproject.toml` for Python 3.13.
- [ ] **Task 1.2: Create Project Structure**
  - Create directories: `src/domain`, `src/application`, `src/infrastructure`, `src/interfaces`, `tests`.

## Task Group 2: Domain Layer
- [ ] **Task 2.1: Implement Task Entity**
  - Create `src/domain/models.py`.
  - Define `Task` dataclass.
- [ ] **Task 2.2: Define Repository Interface**
  - Create `src/domain/repository.py`.
  - Define `TodoRepository` ABC.

## Task Group 3: Infrastructure Layer
- [ ] **Task 3.1: Implement In-Memory Repository**
  - Create `src/infrastructure/memory_repo.py`.
  - Implement `InMemoryTodoRepository`.

## Task Group 4: Application Layer
- [ ] **Task 4.1: Implement Todo Service**
  - Create `src/application/service.py`.
  - Implement logic for Add, List, Update, Delete, Complete.

## Task Group 5: Interface Layer (CLI)
- [ ] **Task 5.1: Implement CLI Commands**
  - Create `src/interfaces/cli.py`.
  - Setup Typer commands and Rich output.
- [ ] **Task 5.2: Create Entry Point**
  - Create `src/main.py`.

## Task Group 6: Testing
- [ ] **Task 6.1: Unit Tests for Service**
  - Verify all business logic.
- [ ] **Task 6.2: Integration Tests for Repository**
  - Verify storage operations.

## Acceptance Checkpoints
- [ ] All `pytest` tests pass.
- [ ] CLI runs without errors on Python 3.13.
- [ ] `add`, `list`, `complete` workflow works end-to-end.
