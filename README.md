# gestor_tareas

Proyecto Python organizado con una estructura de arquitectura limpia.

## Estructura

- `src/domain`: entidades y contratos de repositorio.
- `src/application`: casos de uso de la aplicación.
- `src/infrastructure`: adaptadores de persistencia, como SQLite.
- `src/presentation`: interfaz de línea de comandos.
- `tests`: pruebas automatizadas.

## Ejecución

```bash
python main.py
```

## Pruebas

```bash
python -m unittest discover -s tests -v
```

El gestor permite crear, consultar, listar, actualizar, completar, reabrir y
eliminar tareas. Por defecto, los datos se guardan en `gestor_tareas.db` en el
directorio desde el que se inicia el programa.
