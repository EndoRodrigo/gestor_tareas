import unittest
from unittest.mock import create_autospec

from src.application.use_cases.delete_task import DeleteTaskByIdUseCase
from src.domain.repositories.task_repository import TaskRepository


class TestDeleteTaskUseCase(unittest.TestCase):

    def setUp(self):
        self.repository = create_autospec(TaskRepository, instance=True)
        self.delete_use_case = DeleteTaskByIdUseCase(self.repository)

    def test_delete_task_existente_retorna_true(self):
        self.repository.delete.return_value = True

        result = self.delete_use_case.execute(1)

        self.assertTrue(result)
        self.repository.delete.assert_called_once_with(1)

    def test_delete_task_inexistente_retorna_false(self):
        self.repository.delete.return_value = False
        self.assertFalse(self.delete_use_case.execute(1))
        self.repository.delete.assert_called_once_with(1)