import sqlite3

from application.use_cases import list_tasks
from application.use_cases.create_task import CreateTaskUseCase
from application.use_cases.delete_task import DeleteTaskByIdUseCase
from application.use_cases.get_task_by_id import GetTaskByIdUseCase
from application.use_cases.list_tasks import ListTasksUseCase
from application.use_cases.update_task import UpdateTaskUseCase
from infrastructure.repositories.sqlite_task_repository import SQLiteTaskRepository


# ... tus imports actuales (SQLiteTaskRepository, CreateTaskUseCase, ListTasksUseCase)


def mostrar_menu() -> None:
    print("\n=== Gestor de tareas ===")
    print("1. Crear tarea")
    print("2. Listar tareas")
    print("3. Consultar tareas por ID")
    print("4. Actualizar tareas")
    print("5. Eliminar tareas")
    print("0. Salir")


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

def getTaskForID(task: GetTaskByIdUseCase) -> None:
    id = input("ID: ")
    tarea = task.execute(id)
    if not tarea:
        print("No hay tareas registradas.")
        return
    print(f"Resultado de busqueda: {tarea.id}. {tarea.title}")

def actualizar_tareas(task: UpdateTaskUseCase) -> None:
    id = int(input("ID: "))
    title = input("Título: ")
    description = input("Descripción (opcional): ")

    try:
        tarea = task.execute(task_id=id, title = title, description = description)
        print(f"Tarea actualizada con ID {tarea.id}")
    except ValueError as error:
        print(f"No se pudo actualizar la tarea: {error}")

def eliminar_tareas(task: DeleteTaskByIdUseCase) -> None:
    id = int(input("ID: "))
    tarea = task.execute(id)
    if not tarea:
        print("No hay tareas registradas.")
        return
    else:
        print(f"Eliminado con ID {id}")



def run(database_path: str = "gestor_tareas.db") -> None:
    connection = sqlite3.connect(database_path)

    try:
        repository = SQLiteTaskRepository(connection)
        create_task = CreateTaskUseCase(repository)
        list_tasks = ListTasksUseCase(repository)
        getTask = GetTaskByIdUseCase(repository)
        updateTask = UpdateTaskUseCase(repository)
        deliteTask = DeleteTaskByIdUseCase(repository)

        while True:
            mostrar_menu()
            opcion = input("Elige una opción: ").strip()

            if opcion == "1":
                crear_tarea(create_task)
            elif opcion == "2":
                listar_tareas(list_tasks)
            elif opcion == "3":
                getTaskForID(getTask)
            elif opcion == "4":
                actualizar_tareas(updateTask)
            elif opcion == "5":
                eliminar_tareas(deliteTask)
            elif opcion == "0":
                print("¡Hasta luego!")
                break
            else:
                print("Opción no válida, intenta de nuevo.")
    finally:
        connection.close()


if __name__ == "__main__":
    run()