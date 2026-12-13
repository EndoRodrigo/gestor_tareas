from src.domain.entities.task import Task
from src.domain.repositories.task_repository import TaskRepository


class DeleteTaskByIdUseCase:

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self, task_id: int) -> bool:
        return self.repository.delete(task_id)
