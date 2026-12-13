import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from src.presentation.cli import run


class TestCommandLineInterface(unittest.TestCase):
    def test_menu_runs_task_lifecycle(self):
        inputs = [
            "1", "Tarea inicial", "Descripción inicial",
            "6", "1",
            "7", "1",
            "4", "1", "Tarea actualizada", "Descripción actualizada",
            "3", "1",
            "2",
            "5", "1",
            "2",
            "0",
        ]
        output = StringIO()

        with patch("builtins.input", side_effect=inputs), redirect_stdout(output):
            run(":memory:")

        result = output.getvalue()
        self.assertIn("Tarea creada con ID 1", result)
        self.assertIn("Tarea completada con ID 1", result)
        self.assertIn("Tarea reabierta con ID 1", result)
        self.assertIn("Estado: pendiente", result)
        self.assertIn("[ ] 1. Tarea actualizada", result)
        self.assertIn("Tarea 1 eliminada.", result)
        self.assertIn("No hay tareas registradas.", result)


if __name__ == "__main__":
    unittest.main()