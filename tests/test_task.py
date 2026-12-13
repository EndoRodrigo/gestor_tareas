import unittest
from datetime import datetime

from src.domain.entities.task import Task


class TestTask(unittest.TestCase):

    # ---------- Creación ----------

    def test_crea_tarea_con_valores_por_defecto(self):
        task = Task(id=None, title="Aprender Python")

        self.assertIsNone(task.id)
        self.assertEqual(task.title, "Aprender Python")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)

    def test_crea_tarea_con_todos_los_campos(self):
        fecha = datetime(2026, 1, 1, 10, 0)

        task = Task(
            id=1,
            title="Estudiar",
            description="Capítulo 3",
            completed=True,
            created_at=fecha,
        )

        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Capítulo 3")
        self.assertTrue(task.completed)
        self.assertEqual(task.created_at, fecha)

    def test_created_at_se_asigna_automaticamente(self):
        antes = datetime.now()
        task = Task(id=None, title="Tarea")
        despues = datetime.now()

        self.assertIsInstance(task.created_at, datetime)
        self.assertTrue(antes <= task.created_at <= despues)

    def test_cada_tarea_tiene_su_propio_created_at(self):
        # Verifica que default_factory se evalúa por instancia
        task1 = Task(id=None, title="Uno", created_at=datetime(2020, 1, 1))
        task2 = Task(id=None, title="Dos")

        self.assertNotEqual(task1.created_at, task2.created_at)

    # ---------- Validación ----------

    def test_titulo_vacio_lanza_value_error_al_crear(self):
        with self.assertRaises(ValueError) as ctx:
            Task(id=None, title="")

        self.assertEqual(str(ctx.exception), "El título de la tarea es obligatorio")

    def test_titulo_solo_espacios_lanza_value_error(self):
        with self.assertRaises(ValueError):
            Task(id=None, title="     ")

    def test_titulo_se_limpia_de_espacios_al_crear(self):
        task = Task(id=None, title="   Aprender Python   ")

        self.assertEqual(task.title, "Aprender Python")

    def test_validate_lanza_error_si_el_titulo_se_vacia_despues(self):
        task = Task(id=1, title="Válido")
        task.title = ""

        with self.assertRaises(ValueError):
            task.validate()

    def test_validate_limpia_espacios_de_un_titulo_modificado(self):
        task = Task(id=1, title="Válido")
        task.title = "  Nuevo título  "

        task.validate()

        self.assertEqual(task.title, "Nuevo título")

    # ---------- Estado ----------

    def test_complete_marca_la_tarea_como_completada(self):
        task = Task(id=1, title="Tarea")

        task.complete()

        self.assertTrue(task.completed)

    def test_complete_es_idempotente(self):
        task = Task(id=1, title="Tarea")

        task.complete()
        task.complete()

        self.assertTrue(task.completed)

    def test_reopen_marca_la_tarea_como_pendiente(self):
        task = Task(id=1, title="Tarea", completed=True)

        task.reopen()

        self.assertFalse(task.completed)

    def test_complete_y_reopen_se_pueden_alternar(self):
        task = Task(id=1, title="Tarea")

        task.complete()
        task.reopen()
        task.complete()

        self.assertTrue(task.completed)


if __name__ == "__main__":
    unittest.main()