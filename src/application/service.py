from typing import List, Optional
from src.domain.models import Task
from src.domain.repository import TodoRepository

class TodoService:
    def __init__(self, repository: TodoRepository):
        self.repository = repository

    def add_task(self, title: str, description: str) -> Task:
        task = Task(id=0, title=title, description=description)
        self.repository.add(task)
        return task

    def list_tasks(self) -> List[Task]:
        return self.repository.get_all()

    def mark_complete(self, task_id: int) -> bool:
        task = self.repository.get_by_id(task_id)
        if task:
            task.is_completed = True
            return self.repository.update(task)
        return False

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        task = self.repository.get_by_id(task_id)
        if task:
            if title:
                task.title = title
            if description:
                task.description = description
            return self.repository.update(task)
        return False

    def delete_task(self, task_id: int) -> bool:
        return self.repository.delete(task_id)
