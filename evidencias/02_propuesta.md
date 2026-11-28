### tareas.py

```python
PRIORIDADES_VALIDAS = {"alta", "media", "baja"}


def agregar(tareas, titulo, prioridad="media"):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    if prioridad not in PRIORIDADES_VALIDAS:
        raise ValueError("Prioridad inválida")
    tarea = {
        "id": len(tareas) + 1,
        "titulo": titulo,
        "prioridad": prioridad,
    }
    tareas.append(tarea)
    return tarea


def pendientes(tareas):
    return list(tareas)


def filtrar_por_prioridad(tareas, prioridad):
    if prioridad not in PRIORIDADES_VALIDAS:
        raise ValueError("Prioridad inválida")
    return [
        tarea for tarea in tareas
        if tarea.get("prioridad") == prioridad
    ]
```

### tests/test_tareas.py

```python
import unittest

class TestPrioridad(unittest.TestCase):
    def test_default_prioridad(self):
        tareas = []
        tarea = agregar(tareas, "Tarea 1")
        self.assertEqual(tarea["prioridad"], "media")
    
    def test_invalid_prioridad(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Tarea 1", "alta")
    
    def test_invalid_prioridad_with_non_string(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Tarea 1", 1)
    
    def test_invalid_prioridad_with_empty_string(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Tarea 1", "")

    def test_default_pendientes(self):
        tareas = []
        tarea = agregar(tareas, "Tarea 1")
        self.assertEqual(pendientes(tareas), [tarea])
    
    def test_default_filtering(self):
        tareas = []
        tarea = agregar(tareas, "Tarea 1", "media")
        tareas.append( agregar(tareas, "Tarea 2", "alta"))
        tareas.append( agregar(tareas, "Tarea 3", "baja"))
        filtered_tareas = filtrar_por_prioridad(tareas, "media")
        self.assertEqual(filtered_tareas, [tarea, tareas[1]])

if __name__ == "__main__":
    unittest.main()
```