import sqlite3

from src.domain.entities.task import Task
from src.domain.repositories.task_repository import TaskRepository
from src.infrastructure.persistence.sqlite_task_data_source import SQLiteTaskDataSource


class SQLiteTaskRepository(TaskRepository):
    def __init__(self, connection: sqlite3.Connection):
        self.data_source = SQLiteTaskDataSource(connection)

    def save(self, task: Task) -> Task:
        return self.data_source.save(task)

    def get_by_id(self, task_id: int) -> Task | None:
        return self.data_source.get_by_id(task_id)

    def get_all(self) -> list[Task]:
        return self.data_source.get_all()

    def delete(self, task_id: int) -> bool:
        return self.data_source.delete(task_id)
