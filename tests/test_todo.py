import pytest
from src.todo import Task, TaskManager

def test_task_creation():
    task = Task(id=1, title="Test Task")
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == ""
    assert task.completed is False

def test_task_creation_with_all_fields():
    task = Task(id=2, title="Test Task 2", description="Desc", completed=True)
    assert task.id == 2
    assert task.title == "Test Task 2"
    assert task.description == "Desc"
    assert task.completed is True

def test_task_creation_empty_title_raises_error():
    with pytest.raises(ValueError, match="Title cannot be empty"):
        Task(id=1, title="")

def test_task_manager_init():
    manager = TaskManager()
    assert manager.tasks == {}
    assert manager._next_id == 1

def test_add_task():
    manager = TaskManager()
    task = manager.add_task("Buy Milk", "2%")
    assert task.id == 1
    assert task.title == "Buy Milk"
    assert task.description == "2%"
    assert task.completed is False
    assert len(manager.tasks) == 1
    assert manager._next_id == 2

def test_add_task_empty_title_raises_error():
    manager = TaskManager()
    with pytest.raises(ValueError, match="Title cannot be empty"):
        manager.add_task("")

def test_get_all_tasks():
    manager = TaskManager()
    manager.add_task("Task 1")
    manager.add_task("Task 2")
    tasks = manager.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "Task 1"
    assert tasks[1].title == "Task 2"

def test_mark_complete():
    manager = TaskManager()
    task = manager.add_task("Task 1")
    assert task.completed is False
    
    result = manager.mark_complete(task.id)
    assert result is True
    assert task.completed is True

def test_mark_complete_not_found():
    manager = TaskManager()
    result = manager.mark_complete(999)
    assert result is False

def test_update_task():
    manager = TaskManager()
    task = manager.add_task("Old Title", "Old Desc")
    
    result = manager.update_task(task.id, title="New Title", description="New Desc")
    assert result is True
    assert task.title == "New Title"
    assert task.description == "New Desc"

def test_update_task_partial():
    manager = TaskManager()
    task = manager.add_task("Old Title", "Old Desc")
    
    result = manager.update_task(task.id, title="New Title")
    assert result is True
    assert task.title == "New Title"
    assert task.description == "Old Desc"

def test_update_task_not_found():
    manager = TaskManager()
    result = manager.update_task(999, title="New Title")
    assert result is False

def test_update_task_empty_title_raises_error():
    manager = TaskManager()
    task = manager.add_task("Old Title")
    with pytest.raises(ValueError, match="Title cannot be empty"):
        manager.update_task(task.id, title="")

def test_delete_task():
    manager = TaskManager()
    task = manager.add_task("Task 1")
    assert len(manager.tasks) == 1
    
    result = manager.delete_task(task.id)
    assert result is True
    assert len(manager.tasks) == 0

def test_delete_task_not_found():
    manager = TaskManager()
    result = manager.delete_task(999)
    assert result is False
