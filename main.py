


from src.data.datasources.task_slite_data_sources import TaskSliteDataSources
from src.domain.usecases.create_task_usecases import CreateTaskUseCases

# Creamos la implementación concreta
repository = TaskSliteDataSources()

# Inyectamos la dependencia
create_task = CreateTaskUseCases(repository)

# Ejecutamos el caso de uso
task = create_task.execute(
    title="Aprender Clean Architecture",
    description="Construir aplicaciones profesionales con Python"
)

taskS = create_task.execute(
    title="Aprender Clean Architecture",
    description="Construir aplicaciones profesionales con Python"
)

print("Tarea creada correctamente")
print("----------------------------")
print("ID:", task.id)
print("Título:", task.title)
print("Descripción:", task.description)
print("Cimpletada: ", task.completed)

print()

print("Tarea creada correctamente")
print("----------------------------")
print("ID:", taskS.id)
print("Título:", taskS.title)
print("Descripción:", taskS.description)
print("Cimpletada: ", taskS.completed)

# Consultamos las tareas
tasks = repository.get_all()

print("\nListado de tareas:")

for item in tasks:
    print(item.id, item.title)

print()
 
# Consultar tareas por ID
taskId = repository.get_by_id(1)
print("Tarea encontra correctamente")
print("----------------------------")
print("ID:", taskId.id)
print("Título:", taskId.title)
print("Descripción:", taskId.description)
print("Completada: ", taskId.completed)

print()

# Eliminar una tarea
taskDel = repository.delete(1)
if taskDel:
    print("Tarea eliminada: ", taskDel)
