import unittest

import tareas as tareas_mod
from tareas import agregar, pendientes


class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)

    def test_prioridad_por_defecto(self):
        self.assertEqual(agregar([], "Leer")["prioridad"], "media")

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    def test_agregar_acepta_las_tres_prioridades(self):
        for prioridad in ("alta", "media", "baja"):
            with self.subTest(prioridad=prioridad):
                tarea = agregar([], "Leer", prioridad)
                self.assertEqual(tarea["prioridad"], prioridad)

    def test_agregar_rechaza_prioridad_invalida(self):
        for prioridad in ("urgente", "ALTA", ""):
            with self.subTest(prioridad=prioridad):
                with self.assertRaises(ValueError):
                    agregar([], "Leer", prioridad)

    def test_agregar_rechaza_prioridad_no_textual(self):
        with self.assertRaisesRegex(ValueError, "Prioridad inválida"):
            agregar([], "Leer", [])

    def test_filtrar_por_prioridad_devuelve_coincidencias(self):
        tareas = [
            {"id": 1, "titulo": "A", "prioridad": "alta"},
            {"id": 2, "titulo": "B", "prioridad": "media"},
            {"id": 3, "titulo": "C", "prioridad": "alta"},
        ]

        self.assertEqual(
            tareas_mod.filtrar_por_prioridad(tareas, "alta"),
            [tareas[0], tareas[2]],
        )

    def test_filtrar_por_prioridad_rechaza_valor_invalido(self):
        with self.assertRaises(ValueError):
            tareas_mod.filtrar_por_prioridad([], "urgente")

    def test_filtrar_rechaza_prioridad_no_textual(self):
        with self.assertRaisesRegex(ValueError, "Prioridad inválida"):
            tareas_mod.filtrar_por_prioridad([], [])

    def test_filtrar_ignora_tarea_legacy_sin_prioridad(self):
        tareas = [
            {"id": 1, "titulo": "Antigua"},
            {"id": 2, "titulo": "Nueva", "prioridad": "media"},
        ]

        self.assertEqual(
            tareas_mod.filtrar_por_prioridad(tareas, "media"),
            [tareas[1]],
        )


if __name__ == "__main__":
    unittest.main()
