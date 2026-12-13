import sqlite3
from datetime import datetime

from src.domain.entities import task
from src.domain.entities.task import Task


class SQLiteTaskDataSource:
    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection
        self.connection.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self) -> None:
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL
            )
            """
        )
        self.connection.commit()

    def save(self, task: Task) -> Task:
        if task.id is None:
            cursor = self.connection.execute(
                """
                INSERT INTO tasks
                (title, description, completed, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (
                    task.title,
                    task.description,
                    int(task.completed),
                    task.created_at.isoformat(),
                ),
            )
            task.id = cursor.lastrowid
        else:
            cursor = self.connection.execute(
                """
                UPDATE tasks
                SET title = ?, description = ?, completed = ?, created_at = ?
                WHERE id = ?
                """,
                (
                    task.title,
                    task.description,
                    int(task.completed),
                    task.created_at.isoformat(),
                    task.id,
                ),
            )
            
            if cursor.rowcount == 0:
                raise ValueError(f"Task with id {task.id} does not exist.")
    

        self.connection.commit()
        return task

    def get_by_id(self, task_id: int) -> Task | None:
        cursor = self.connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,),
        )
        row = cursor.fetchone()
        return self._row_to_task(row) if row else None

    def get_all(self) -> list[Task]:
        cursor = self.connection.execute("SELECT * FROM tasks ORDER BY id")
        return [self._row_to_task(row) for row in cursor.fetchall()]

    def delete(self, task_id: int) -> bool:
        cursor = self.connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,),
        )
        if cursor.rowcount == 0:
            raise ValueError(f"Task with id {task.id} does not exist.")

        self.connection.commit()
        return cursor.rowcount == 1

    @staticmethod
    def _row_to_task(row: sqlite3.Row) -> Task:
        return Task(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            completed=bool(row["completed"]),
            created_at=datetime.fromisoformat(row["created_at"]),
        )
