
import sqlite3

from src.databases.sqlite_task_repository import SQLiteTaskRepository
from src.domain.usecases.create_task_usecases import CreateTaskUseCases


def main():
    connection = sqlite3.connect("gestor_tareas.db")

    try:
        repository = SQLiteTaskRepository(connection)
        create_task = CreateTaskUseCases(repository)

        task = create_task.execute(
            title="Aprender SQLite",
            description="Implementar persistencia con Clean Architecture"
        )

        print("Tarea creada correctamente")
        print("ID:", task.id)
        print("Título:", task.title)
        print("Descripción:", task.description)
        print("Completada:", task.completed)
        print("Creada en:", task.created_at)

        print("\nListado de tareas:")
        for item in repository.get_all():
            print(item.id, item.title, item.completed)

    finally:
        connection.close()


if __name__ == "__main__":
    main()
