from typing import Optional

from src.domain.repositories.task_repository import TaskRepository
from src.domain.entities.task import Task



class TaskSliteDataSources(TaskRepository):
    
    def __init__(self):
        self.tasks = {}
        self.next_id = 1
        
    def save(self, task: Task) -> Task:
        if task.id is None:
            task.id = self.next_id
            self.next_id += 1
        self.tasks[task.id] = task
        return task

    def get_by_id(self, task_id: int) -> Optional[Task]:
        return self.tasks.get(task_id)

    def get_all(self) -> list[Task]:
        return list(self.tasks.values())

    def delete(self, task_id: int) -> bool:
        if task_id not in self.tasks:
            return False
        del self.tasks[task_id]
        return True
        
    
        