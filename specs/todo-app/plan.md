# Architectural Plan: Todo CLI App

## 1. Scope and Dependencies
- **In Scope**:
  - Core domain logic (Task entity, TodoManager service).
  - Repository pattern for in-memory storage.
  - CLI adapter using `Typer` (recommended for CLI) and `Rich`.
- **Out of Scope**:
  - File/DB persistence.
  - User authentication.
- **Dependencies**:
  - `typer`: CLI command handling.
  - `rich`: TUI formatting and tables.
  - `pytest`: Testing framework.

## 2. Key Decisions and Rationale
- **Decision 1: Repository Pattern**: Abstract storage behind an interface. This allows switching to a database later without changing business logic.
- **Decision 2: Domain-Driven Design (Lite)**: Keep entities (Task) separate from services (TodoManager).
- **Decision 3: Typer for CLI**: While `Rich` handles UI, `Typer` provides a robust framework for command-line arguments and subcommands.

## 3. Interfaces and API Contracts
- **TodoRepository (Abstract)**:
  - `add(task: Task) -> int`
  - `get_all() -> List[Task]`
  - `update(task_id: int, updates: dict) -> bool`
  - `delete(task_id: int) -> bool`
  - `get_by_id(task_id: int) -> Optional[Task]`

## 4. Data Management
- **Task Entity**:
  ```python
  class Task:
      id: int
      title: str
      description: str
      is_completed: bool
      created_at: datetime
  ```
- **In-Memory Store**: A simple dictionary mapping IDs to Task objects.

## 5. Implementation Strategy
- `src/domain/`: Task entity and Repository interface.
- `src/infrastructure/`: InMemoryRepository implementation.
- `src/application/`: TodoService for business logic orchestration.
- `src/interfaces/`: Typer/Rich CLI implementation.

## 6. Evaluation and Validation
- **Definition of Done**:
  - All unit tests pass.
  - CLI commands match specification.
  - Code passes linting (ruff).

## 7. Risks and Mitigations
- **Risk**: In-memory data loss.
- **Mitigation**: Clear documentation that this is "Phase I".
