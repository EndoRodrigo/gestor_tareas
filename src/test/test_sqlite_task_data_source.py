
from datetime import datetime
import sqlite3
import unittest

from src.domain.entities.task import Task
from src.infrastructure.persistence.sqlite_task_data_source import SQLiteTaskDataSource



class TestSQLiteTaskDataSource(unittest.TestCase):

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.data_source = SQLiteTaskDataSource(self.connection)

    def tearDown(self):
        self.connection.close()

    def test_save_and_get_by_id(self):
        task = Task(
            id=None,
            title="Aprender SQLite",
            description="Pruebas de integración"
        )

        saved_task = self.data_source.save(task)
        result = self.data_source.get_by_id(saved_task.id)

        self.assertIsNotNone(result)
        self.assertEqual(result.title, "Aprender SQLite")
        self.assertEqual(result.description, "Pruebas de integración")

    def test_get_by_id_returns_none_when_not_found(self):
        result = self.data_source.get_by_id(999)

        self.assertIsNone(result)

    def test_get_all(self):
        self.data_source.save(
            Task(id=None, title="Tarea 1")
        )
        self.data_source.save(
            Task(id=None, title="Tarea 2")
        )

        result = self.data_source.get_all()

        self.assertEqual(len(result), 2)

    def test_delete(self):
        task = self.data_source.save(
            Task(id=None, title="Eliminar tarea")
        )

        deleted = self.data_source.delete(task.id)

        self.assertTrue(deleted)
        self.assertIsNone(
            self.data_source.get_by_id(task.id)
        )

    def test_delete_nonexistent_task(self):
        deleted = self.data_source.delete(999)

        self.assertFalse(deleted)
        
    def test_update_task(self):

        task = self.data_source.save(
            Task(id=None, title="Tarea original")
        )

        task.title = "Tarea actualizada"

        print(f"Task ID before update: {task.id}, Title: {task.title}")
        updated_task = self.data_source.save(task)

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "Tarea actualizada")

        result = self.data_source.get_by_id(task.id)

        self.assertEqual(result.title, "Tarea actualizada")
        
        

def test_created_at_is_preserved(self):

    original_date = datetime(2026, 1, 15, 10, 30, 0)

    task = Task(
        id=None,
        title="Tarea con fecha",
        created_at=original_date
    )

    saved_task = self.data_source.save(task)
    saved_task.title = "Tarea actualizada"
    self.data_source.save(saved_task)
    result = self.data_source.get_by_id(saved_task.id)
    self.assertEqual(result.created_at, original_date)
    
def test_update_nonexistent_task(self):
    task = Task(id=999,title="Tarea inexistente")
    with self.assertRaises(ValueError):
            self.data_source.save(task)


if __name__ == "__main__":
    unittest.main()
