
from datetime import datetime
import sqlite3
import unittest

from src.application.use_cases.create_task import CreateTaskUseCase
from src.application.use_cases.list_tasks import ListTasksUseCase
from src.domain.entities.task import Task
from src.infrastructure.persistence.sqlite_task_data_source import SQLiteTaskDataSource
from src.infrastructure.repositories.sqlite_task_repository import SQLiteTaskRepository



class TestSQLiteTaskDataSource(unittest.TestCase):

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.repository = SQLiteTaskRepository(self.connection)

        self.create_task = CreateTaskUseCase(self.repository)
        self.list_tasks = ListTasksUseCase(self.repository)

    def tearDown(self):
        self.connection.close()

    def test_create_and_list_tasks(self):
        created_task = self.create_task.execute(
            title="Aprender integración",
            description="Probar todas las capas"
        )

        tasks = self.list_tasks.execute()

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].id, created_task.id)
        self.assertEqual(tasks[0].title, "Aprender integración")


if __name__ == "__main__":
    unittest.main()
