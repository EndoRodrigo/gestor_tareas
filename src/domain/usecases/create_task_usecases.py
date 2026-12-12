from src.domain.repositories.task_repository import TaskRepository
from src.domain.entities.task import Task



class CreateTaskUseCases:
    
    def __init__(self, repository: TaskRepository):
        self.repository = repository
    
    def execute(self, title: str, description: str = "") -> Task:
        task = Task(
            id=None,
            title=title,
            description=description
        )
        return self.repository.save(task)