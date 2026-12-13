import unittest
from unittest.mock import create_autospec

from application.use_cases.delete_task import DeleteTaskByIdUseCase
from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository


class TestDeleteTaskUseCase(unittest.TestCase):

    def setUp(self):
        self.repository = create_autospec(TaskRepository, instance=True)
        self.delete_use_case = DeleteTaskByIdUseCase(self.repository)

    def test_delete_task_existente_retorna_true(self):
        task = Task(id=1, title="Aprender Python", description="Estudiar fundamentos")
        self.repository.get_by_id.return_value = task
        self.repository.save.side_effect = lambda task: task

        result = self.delete_use_case.execute(1)

        self.assertTrue(result)
        self.repository.delete.assert_called_once_with(1)

    def test_delete_task_inexistente_lanza_value_error(self):
        self.repository.delete.return_value = False
        self.assertFalse(self.delete_use_case.execute(1))