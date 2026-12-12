
import unittest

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


