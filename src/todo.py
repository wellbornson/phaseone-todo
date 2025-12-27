from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        if not self.title:
            raise ValueError("Title cannot be empty")

class TaskManager:
    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        if not title:
            raise ValueError("Title cannot be empty")
        
        task = Task(id=self._next_id, title=title, description=description)
        self.tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        return sorted(self.tasks.values(), key=lambda t: t.id)
        
    def get_task(self, task_id: int) -> Optional[Task]:
        return self.tasks.get(task_id)

    def mark_complete(self, task_id: int) -> bool:
        task = self.tasks.get(task_id)
        if task:
            task.completed = True
            return True
        return False

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        task = self.tasks.get(task_id)
        if not task:
            return False
        
        if title is not None:
            if not title:
                raise ValueError("Title cannot be empty")
            task.title = title
        
        if description is not None:
            task.description = description
            
        return True

    def delete_task(self, task_id: int) -> bool:
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False