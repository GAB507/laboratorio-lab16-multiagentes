PRIORIDADES_VALIDAS = {"alta", "media", "baja"}


def _validar_prioridad(prioridad):
    if not isinstance(prioridad, str) or prioridad not in PRIORIDADES_VALIDAS:
        raise ValueError("Prioridad inválida")


def agregar(tareas, titulo, prioridad="media"):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    _validar_prioridad(prioridad)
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
    _validar_prioridad(prioridad)
    return [
        tarea for tarea in tareas
        if tarea.get("prioridad") == prioridad
    ]
