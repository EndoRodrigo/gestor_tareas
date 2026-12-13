from abc import ABC

from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository


class UpdateTaskUseCase():

    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def execute(self, task_id: int, title: str, descriptin: str) -> Task | None:
        task = self.repository.get_by_id(task_id)
        if task is None:
            raise ValueError(f"No such task with id {task_id}")

        task.title = title
        task.description = descriptin
        task.validate()
        return self.repository.save(task)