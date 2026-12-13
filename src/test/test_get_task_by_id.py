import unittest
from unittest.mock import create_autospec

from src.domain.entities.task import Task
from src.domain.repositories.task_repository import TaskRepository
from src.application.use_cases.get_task_by_id import GetTaskByIdUseCase


class TestGetTaskByIdUseCase(unittest.TestCase):

    def setUp(self):
        self.repository = create_autospec(TaskRepository,instance=True)
        self.use_case = GetTaskByIdUseCase(self.repository)

    def test_get_existing_task(self):
        expected_task = Task(
            id=1,
            title="Aprender Python"
        )

        self.repository.get_by_id.return_value = expected_task

        result = self.use_case.execute(1)

        self.assertEqual(result, expected_task)
        self.repository.get_by_id.assert_called_once_with(1)

    def test_get_nonexistent_task(self):
        self.repository.get_by_id.return_value = None

        result = self.use_case.execute(999)

        self.assertIsNone(result)
        self.repository.get_by_id.assert_called_once_with(999)


if __name__ == "__main__":
    unittest.main()
