from typing import List, Optional, Dict
from src.domain.models import Task
from src.domain.repository import TodoRepository

class InMemoryTodoRepository(TodoRepository):
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, task: Task) -> int:
        task.id = self._next_id
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task.id

    def get_all(self) -> List[Task]:
        return list(self._tasks.values())

    def get_by_id(self, task_id: int) -> Optional[Task]:
        return self._tasks.get(task_id)

    def update(self, task: Task) -> bool:
        if task.id in self._tasks:
            self._tasks[task.id] = task
            return True
        return False

    def delete(self, task_id: int) -> bool:
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
