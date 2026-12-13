
import sqlite3

from src.application.use_cases.create_task import CreateTaskUseCase
from src.application.use_cases.list_tasks import ListTasksUseCase
from src.infrastructure.repositories.sqlite_task_repository import (
    SQLiteTaskRepository
)


def run(database_path: str = "gestor_tareas.db") -> None:
    connection = sqlite3.connect(database_path)

    try:
        repository = SQLiteTaskRepository(connection)

        create_task = CreateTaskUseCase(repository)
        list_tasks = ListTasksUseCase(repository)

        task = create_task.execute(
            title="Aprender SQLite",
            description="Implementar persistencia con Clean Architecture",
        )

        print("Tarea creada correctamente")
        print("ID:", task.id)
        print("Título:", task.title)
        print("Descripción:", task.description)
        print("Completada:", task.completed)
        print("Creada en:", task.created_at)

        print("\nListado de tareas:")
        for item in list_tasks.execute():
            print(item.id, item.title, item.completed)

    finally:
        connection.close()


if __name__ == "__main__":
    run()
