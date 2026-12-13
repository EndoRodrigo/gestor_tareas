
import unittest
from unittest.mock import create_autospec

from src.domain.repositories.task_repository import TaskRepository
from src.domain.usecases.create_task_usecases import CreateTaskUseCases
from src.domain.entities.task import Task


class TestTask(unittest.TestCase):

    def test_create_task(self):

        task = Task(
            id=1,
            title="Aprender Python",
            description="Estudiar arquitectura limpia"
        )

        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Aprender Python")
        self.assertFalse(task.completed)

    def test_title_is_required(self):

        with self.assertRaises(ValueError):
            Task(
                id=1,
                title="   "
            )

    def test_complete_task(self):

        task = Task(
            id=1,
            title="Aprender Python"
        )

        task.complete()

        self.assertTrue(task.completed)

    def test_reopen_task(self):

        task = Task(
            id=1,
            title="Aprender Python"
        )

        task.complete()
        task.reopen()

        self.assertFalse(task.completed)

class TestCreateTaskUseCase(unittest.TestCase):

    def setUp(self):
        self.repository = create_autospec(
            TaskRepository,
            instance=True
        )

        self.use_case = CreateTaskUseCases(
            self.repository
        )

    def test_create_task_successfully(self):

        self.repository.save.side_effect = lambda task: task

        result = self.use_case.execute(
            title="Aprender Clean Architecture",
            description="Estudiar pruebas unitarias"
        )

        self.assertIsInstance(result, Task)

        self.assertEqual(
            result.title,
            "Aprender Clean Architecture"
        )

        self.repository.save.assert_called_once()

    def test_create_task_with_empty_title(self):

        with self.assertRaises(ValueError):
            self.use_case.execute(
                title="   ",
                description="Prueba de validación"
            )

        self.repository.save.assert_not_called()

