import unittest
from unittest.mock import create_autospec

from src.domain.entities.task import Task
from src.domain.repositories.task_repository import TaskRepository
from src.application.use_cases.list_tasks import ListTasksUseCase


class TestListTasksUseCase(unittest.TestCase):

    def setUp(self):
        self.repository = create_autospec(TaskRepository, instance=True)
        self.list_use_case = ListTasksUseCase(self.repository)

    def test_list_tasks_retorna_lista_vacia_si_no_hay_tareas(self):
        self.repository.get_all.return_value = []  # <- ajusta el nombre del método

        result = self.list_use_case.execute()

        self.assertEqual(result, [])
        self.repository.get_all.assert_called_once_with()

    def test_list_tasks_retorna_todas_las_tareas(self):
        task1 = Task(id=1, title="Aprender Python")
        task2 = Task(id=2, title="Aprender SQLite", completed=True)
        self.repository.get_all.return_value = [task1, task2]

        result = self.list_use_case.execute()

        self.assertEqual(len(result), 2)
        self.assertEqual(result, [task1, task2])

    def test_list_tasks_conserva_el_orden_del_repositorio(self):
        task1 = Task(id=1, title="Primera")
        task2 = Task(id=2, title="Segunda")
        task3 = Task(id=3, title="Tercera")
        self.repository.get_all.return_value = [task3, task1, task2]

        result = self.list_use_case.execute()

        self.assertEqual([t.id for t in result], [3, 1, 2])

    def test_list_tasks_no_modifica_las_tareas(self):
        task = Task(id=1, title="Tarea", description="Detalle", completed=True)
        self.repository.get_all.return_value = [task]

        result = self.list_use_case.execute()

        self.assertEqual(result[0].title, "Tarea")
        self.assertEqual(result[0].description, "Detalle")
        self.assertTrue(result[0].completed)
        self.repository.save.assert_not_called()


if __name__ == "__main__":
    unittest.main()