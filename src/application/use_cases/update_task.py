from abc import ABC

from src.domain.entities.task import Task
from src.domain.repositories.task_repository import TaskRepository


class UpdateTaskUseCase:

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self, task_id: int, title: str, description: str) -> Task | None:
        task = self.repository.get_by_id(task_id)
        if task is None:
            raise ValueError(f"No such task with id {task_id}")

        task.title = title
        task.description = description
        task.validate()
        return self.repository.save(task)