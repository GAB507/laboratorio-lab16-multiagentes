1) Para conservar la API anterior agregar(tareas, titulo) y pendientes(tareas), no hay necesidad de cambios en el código ya que las funciones ya están definidas para estos usos.

2) Para prioridades alta, media, baja y valor por defecto media, se puede modificar la función agregar(tareas, titulo, prioridad="media") para que tenga como valor por defecto "media". Esto se puede hacer simplemente redefiniendo la función o simplemente modificando la línea que inicializa el parámetro "prioridad". Por ejemplo:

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

3) Para rechazar otros valores con ValueError, se puede simplemente añadir una verificación adicional dentro de la función agregar(tareas, titulo, prioridad="media"). Por ejemplo:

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

4) Para crear filtrar_por_prioridad(tareas, prioridad), se puede simplemente definir una nueva función que reciba el conjunto de tareas y una prioridad como parámetros. Por ejemplo:

```python
def filtrar_por_prioridad(tareas, prioridad):
    if prioridad not in PRIORIDADES_VALIDAS:
        raise ValueError("Prioridad inválida")
    return [
        tarea for tarea in tareas
        if tarea.get("prioridad") == prioridad
    ]
```

5) Para conservar las pruebas base y añadir pruebas de default, invalidez, filtro y regresión, se puede simplemente añadir nuevas pruebas a la función agregar(tareas, titulo, prioridad="media") para probar diferentes casos. Por ejemplo:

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

Estas pruebas verifican que la función agregar(tareas, titulo, prioridad="media") funcione correctamente con diferentes casos, incluyendo los casos base, los casos inválidos y los casos de filtrado.