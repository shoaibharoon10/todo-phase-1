# ADR 001: In-memory Repository Pattern

## Status
Accepted

## Context
We need a way to store and retrieve Todo tasks. For Phase I, the requirement is in-memory storage. However, we want to ensure the system is extensible for future persistent storage (databases).

## Decision
We will implement the Repository Pattern. We will define an abstract base class `TodoRepository` and a concrete implementation `InMemoryTodoRepository`. Business logic will depend on the abstraction, not the implementation.

## Consequences
- **Positive**: Clean separation of concerns; easy to test with mocks; easy to swap storage later.
- **Negative**: Slightly more boilerplate code initially.
- **Neutral**: Data is lost on application restart.
