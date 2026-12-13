from abc import ABC

from src.domain.entities.task import Task
from src.domain.repositories.task_repository import TaskRepository


class CompletedTaskUseCase:

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self, id: int) -> Task | None:
        task = self.repository.get_by_id(id)
        if task is None:
            raise ValueError(f"No such task with id {id}")

        task.complete()
        return self.repository.save(task)