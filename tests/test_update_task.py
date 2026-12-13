import unittest
from unittest.mock import create_autospec

from src.domain.entities.task import Task
from src.domain.repositories.task_repository import TaskRepository
from src.application.use_cases.update_task import UpdateTaskUseCase


class TestUpdateTaskUseCase(unittest.TestCase):

    def setUp(self):
        self.repository = create_autospec(TaskRepository, instance=True)
        self.update_use_case = UpdateTaskUseCase(self.repository)

    def test_update_task_actualiza_titulo_y_descripcion(self):
        task = Task(id=1, title="Aprender Python", description="Estudiar fundamentos")
        self.repository.get_by_id.return_value = task
        self.repository.save.side_effect = lambda task: task

        result = self.update_use_case.execute(
            task_id=1,
            title="Aprender Clean Architecture",
            description="Estudiar arquitectura por capas",
        )

        self.assertEqual(result.title, "Aprender Clean Architecture")
        self.assertEqual(result.description, "Estudiar arquitectura por capas")
        self.repository.get_by_id.assert_called_once_with(1)
        self.repository.save.assert_called_once_with(task)

    def test_update_task_inexistente_lanza_value_error(self):
        self.repository.get_by_id.return_value = None

        with self.assertRaises(ValueError) as ctx:
            self.update_use_case.execute(
                task_id=99, title="Nuevo", description="Nueva"
            )

        self.assertIn("99", str(ctx.exception))
        self.repository.save.assert_not_called()

    def test_update_task_con_titulo_invalido_no_guarda(self):
        task = Task(id=1, title="Aprender Python", description="Estudiar fundamentos")
        self.repository.get_by_id.return_value = task

        with self.assertRaises(ValueError):  # ajusta si validate() lanza otra excepción
            self.update_use_case.execute(
                task_id=1, title="", description="Nueva"
            )

        self.repository.save.assert_not_called()


if __name__ == "__main__":
    unittest.main()