"""MCP read-only server for the approved task-priority requirement."""

import importlib.util
from typing import Any


REQUISITO_PRIORIDAD = (
    "Agregar prioridad alta, media o baja; por defecto media. "
    "Rechazar otra prioridad con ValueError. "
    "Crear filtrar_por_prioridad(tareas, prioridad). "
    "Conservar agregar(tareas, titulo) y pendientes(tareas). "
    "Agregar pruebas válidas, inválidas y de regresión."
)


def requisito_prioridad() -> str:
    """Devuelve el requisito autorizado para tareas."""
    return REQUISITO_PRIORIDAD


def extraer_texto(resultado: Any) -> str:
    """Rechaza errores MCP y devuelve únicamente bloques de texto."""
    if resultado.is_error:
        raise RuntimeError("Falló la herramienta MCP")

    from mcp.types import TextContent

    return "\n".join(
        bloque.text
        for bloque in resultado.content
        if isinstance(bloque, TextContent)
    )


def crear_servidor():
    """Crea el servidor cuando el SDK está instalado."""
    from mcp.server import MCPServer

    servidor = MCPServer("RequisitosLab")
    servidor.tool()(requisito_prioridad)
    return servidor


mcp = crear_servidor() if importlib.util.find_spec("mcp") else None


async def leer_requisito() -> str:
    """Llama la herramienta mediante el transporte MCP en memoria."""
    if mcp is None:
        raise RuntimeError("Instale las dependencias de requirements.txt")

    from mcp import Client

    async with Client(mcp, mode="legacy") as cliente:
        resultado = await cliente.call_tool("requisito_prioridad", {})
        return extraer_texto(resultado)


if __name__ == "__main__":
    if mcp is None:
        raise SystemExit("Instale las dependencias de requirements.txt")
    mcp.run()
