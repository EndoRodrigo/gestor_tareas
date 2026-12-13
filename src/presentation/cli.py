import sqlite3

from src.application.use_cases.completed_task import CompletedTaskUseCase
from src.application.use_cases.create_task import CreateTaskUseCase
from src.application.use_cases.delete_task import DeleteTaskByIdUseCase
from src.application.use_cases.get_task_by_id import GetTaskByIdUseCase
from src.application.use_cases.list_tasks import ListTasksUseCase
from src.application.use_cases.reopen_task import ReopenTaskUseCase
from src.application.use_cases.update_task import UpdateTaskUseCase
from src.infrastructure.repositories.sqlite_task_repository import SQLiteTaskRepository


def mostrar_menu() -> None:
    print("\n=== Gestor de tareas ===")
    print("1. Crear tarea")
    print("2. Listar tareas")
    print("3. Consultar tarea por ID")
    print("4. Actualizar tarea")
    print("5. Eliminar tarea")
    print("6. Completar tarea")
    print("7. Reabrir tarea")
    print("0. Salir")


def pedir_id() -> int | None:
    texto = input("ID: ").strip()
    try:
        return int(texto)
    except ValueError:
        print("El ID debe ser un número.")
        return None


def crear_tarea(create_task: CreateTaskUseCase) -> None:
    title = input("Título: ")
    description = input("Descripción (opcional): ")

    try:
        task = create_task.execute(title=title, description=description)
        print(f"Tarea creada con ID {task.id}")
    except ValueError as error:
        print(f"No se pudo crear la tarea: {error}")


def listar_tareas(list_tasks: ListTasksUseCase) -> None:
    tareas = list_tasks.execute()

    if not tareas:
        print("No hay tareas registradas.")
        return

    for tarea in tareas:
        estado = "✔" if tarea.completed else " "
        print(f"[{estado}] {tarea.id}. {tarea.title}")


def consultar_tarea(get_task: GetTaskByIdUseCase) -> None:
    task_id = pedir_id()
    if task_id is None:
        return

    tarea = get_task.execute(task_id)
    if tarea is None:
        print(f"No se encontró la tarea con ID {task_id}.")
        return

    estado = "completada" if tarea.completed else "pendiente"
    print(f"Título: {tarea.title}")
    print(f"Descripción: {tarea.description}")
    print(f"Estado: {estado}")


def actualizar_tarea(update_task: UpdateTaskUseCase) -> None:
    task_id = pedir_id()
    if task_id is None:
        return
    title = input("Nuevo título: ")
    description = input("Nueva descripción (opcional): ")
    try:
        tarea = update_task.execute(
            task_id=task_id, title=title, description=description
        )
        print(f"Tarea actualizada con ID {tarea.id}")
    except ValueError as error:
        print(f"No se pudo actualizar la tarea: {error}")


def eliminar_tarea(delete_task: DeleteTaskByIdUseCase) -> None:
    task_id = pedir_id()
    if task_id is None:
        return
    try:
        eliminada = delete_task.execute(task_id)
    except ValueError as error:
        print(f"No se pudo eliminar la tarea: {error}")
        return
    if eliminada:
        print(f"Tarea {task_id} eliminada.")
    else:
        print(f"No se encontró la tarea con ID {task_id}.")


def completar_tarea(update: CompletedTaskUseCase) -> None:
    task_id = pedir_id()

    if task_id is None:
        return
    try:
        update.execute(task_id)
        print(f"Tarea completada con ID {task_id}")

    except ValueError as error:
        print(f"No se pudo completar la tarea: {error}")


def reabrir_tarea(update: ReopenTaskUseCase) -> None:
    task_id = pedir_id()

    if task_id is None:
        return

    try:
        update.execute(task_id)
        print(f"Tarea reabierta con ID {task_id}")
    except ValueError as error:
        print(f"No se pudo reabrir la tarea: {error}")

def run(database_path: str = "gestor_tareas.db") -> None:
    connection = sqlite3.connect(database_path)

    try:
        repository = SQLiteTaskRepository(connection)
        create_task = CreateTaskUseCase(repository)
        list_tasks = ListTasksUseCase(repository)
        get_task = GetTaskByIdUseCase(repository)
        update_task = UpdateTaskUseCase(repository)
        delete_task = DeleteTaskByIdUseCase(repository)
        complete_task = CompletedTaskUseCase(repository)
        reopen_task = ReopenTaskUseCase(repository)

        acciones = {
            "1": lambda: crear_tarea(create_task),
            "2": lambda: listar_tareas(list_tasks),
            "3": lambda: consultar_tarea(get_task),
            "4": lambda: actualizar_tarea(update_task),
            "5": lambda: eliminar_tarea(delete_task),
            "6": lambda: completar_tarea(complete_task),
            "7": lambda: reabrir_tarea(reopen_task),
        }

        while True:
            mostrar_menu()
            opcion = input("Elige una opción: ").strip()

            if opcion == "0":
                print("¡Hasta luego!")
                break

            accion = acciones.get(opcion)
            if accion is None:
                print("Opción no válida, intenta de nuevo.")
            else:
                accion()
    finally:
        connection.close()


if __name__ == "__main__":
    run()