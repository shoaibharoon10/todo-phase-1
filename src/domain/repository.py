from abc import ABC, abstractmethod
from typing import List, Optional
from .models import Task

class TodoRepository(ABC):
    @abstractmethod
    def add(self, task: Task) -> int:
        pass

    @abstractmethod
    def get_all(self) -> List[Task]:
        pass

    @abstractmethod
    def get_by_id(self, task_id: int) -> Optional[Task]:
        pass

    @abstractmethod
    def update(self, task: Task) -> bool:
        pass

    @abstractmethod
    def delete(self, task_id: int) -> bool:
        pass
