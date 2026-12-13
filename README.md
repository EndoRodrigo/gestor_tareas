# gestor_tareas

Proyecto Python organizado con una estructura de arquitectura limpia.

## Estructura

- `src/domain`: entidades y contratos de repositorio.
- `src/application`: casos de uso de la aplicación.
- `src/infrastructure`: adaptadores de persistencia, como SQLite.
- `src/presentation`: interfaz de línea de comandos.
- `test`: pruebas.

## Ejecución

```bash
python main.py
```

## Pruebas

```bash
python -m unittest src.tests.test_create_task -v
```
