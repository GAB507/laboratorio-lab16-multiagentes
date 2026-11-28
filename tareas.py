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
