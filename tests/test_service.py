import pytest
from src.application.service import TodoService
from src.infrastructure.memory_repo import InMemoryTodoRepository

@pytest.fixture
def service():
    repo = InMemoryTodoRepository()
    return TodoService(repo)

def test_add_task(service):
    task = service.add_task("Test Title", "Test Desc")
    assert task.id == 1
    assert task.title == "Test Title"
    assert len(service.list_tasks()) == 1

def test_mark_complete(service):
    task = service.add_task("Test", "Desc")
    service.mark_complete(task.id)
    assert service.list_tasks()[0].is_completed is True

def test_update_task(service):
    task = service.add_task("Old", "Old")
    service.update_task(task.id, title="New")
    assert service.list_tasks()[0].title == "New"

def test_delete_task(service):
    task = service.add_task("Delete", "Me")
    service.delete_task(task.id)
    assert len(service.list_tasks()) == 0
