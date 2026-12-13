import unittest
from unittest.mock import create_autospec

from src.application.use_cases.reopen_task import ReopenTaskUseCase
from src.domain.entities.task import Task
from src.domain.repositories.task_repository import TaskRepository


class TestReopenTaskUseCase(unittest.TestCase):
    def setUp(self):
        self.repository = create_autospec(TaskRepository, instance=True)
        self.use_case = ReopenTaskUseCase(self.repository)

    def test_reopens_existing_task(self):
        task = Task(id=1, title="Tarea", completed=True)
        self.repository.get_by_id.return_value = task
        self.repository.save.side_effect = lambda saved_task: saved_task

        result = self.use_case.execute(1)

        self.assertFalse(result.completed)
        self.repository.save.assert_called_once_with(task)

    def test_missing_task_raises_value_error(self):
        self.repository.get_by_id.return_value = None

        with self.assertRaises(ValueError):
            self.use_case.execute(999)

        self.repository.save.assert_not_called()