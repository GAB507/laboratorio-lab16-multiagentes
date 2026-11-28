"""Text-only Planificador, Implementador, and Revisor workflow."""

import asyncio
import subprocess
import sys
from pathlib import Path

from mcp_requisitos import leer_requisito


MODELO = "qwen-coder-1.5b:latest"
EVID = Path("evidencias")


def _chat(**kwargs):
    """Load Ollama only when a live model call is requested."""
    from ollama import chat

    return chat(**kwargs)


def consultar(rol, instruccion, datos):
    respuesta = _chat(
        model=MODELO,
        messages=[
            {"role": "system", "content": f"Rol: {rol}\n{instruccion}"},
            {"role": "user", "content": datos},
        ],
    )
    return respuesta.message.content or ""


async def proponer():
    requisito = await leer_requisito()
    codigo = Path("tareas.py").read_text(encoding="utf-8")

    plan = consultar(
        "planificador",
        "Entrega exactamente cinco puntos en español y nada más: "
        "1) conservar la API anterior agregar(tareas, titulo) y pendientes; "
        "2) prioridades alta, media, baja y valor por defecto media; "
        "3) rechazar otros valores con ValueError; "
        "4) crear filtrar_por_prioridad(tareas, prioridad); "
        "5) conservar las pruebas base y añadir pruebas de default, invalidez, "
        "filtro y regresión. No inventes requisitos; no incluyas bloques de "
        "código, funciones ni código.",
        f"REQUISITO MCP:\n{requisito}\nCÓDIGO ACTUAL:\n{codigo}",
    )
    EVID.mkdir(exist_ok=True)
    (EVID / "01_plan.md").write_text(plan, encoding="utf-8")

    propuesta = consultar(
        "implementador",
        "Propón dos archivos completos y nada más: tareas.py y "
        "tests/test_tareas.py. Separa la respuesta en secciones con esos "
        "nombres y bloques Python. Los tests deben conservar test_agregar y "
        "test_titulo_vacio, y añadir test_prioridad_por_defecto, una prueba "
        "de prioridad inválida, una de filtro y una de regresión. "
        "test_agregar y test_prioridad_por_defecto deben llamar "
        "agregar(tareas, titulo) con dos argumentos; la última debe afirmar "
        "que prioridad es media. Conserva la API antigua; no uses paquetes "
        "externos. No afirmes que ejecutaste los tests. Solo propone; no "
        "apliques cambios.",
        f"REQUISITO MCP:\n{requisito}\nPLAN:\n{plan}\nCÓDIGO ACTUAL:\n{codigo}",
    )
    (EVID / "02_propuesta.md").write_text(propuesta, encoding="utf-8")
    print("Revise evidencias/01_plan.md y evidencias/02_propuesta.md.")


async def revisar():
    requisito = await leer_requisito()
    pruebas = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v",
        ],
        capture_output=True,
        text=True,
        timeout=30,
    )
    evidencia = (
        f"REQUISITO MCP:\n{requisito}\n"
        f"CÓDIGO:\n{Path('tareas.py').read_text(encoding='utf-8')}\n"
        f"TESTS:\n{Path('tests/test_tareas.py').read_text(encoding='utf-8')}\n"
        f"RESULTADO:\nExit code: {pruebas.returncode}\n"
        f"stdout:\n{pruebas.stdout}\n"
        f"stderr:\n{pruebas.stderr}"
    )
    informe = consultar(
        "revisor",
        "Evalúa requisito, seguridad y pruebas. Señala faltantes concretos. "
        "Menciona el exit code de las pruebas en el primer párrafo y compara "
        "su valor con stdout/stderr. Declara que las pruebas pasaron solo si "
        "el exit code es 0; no inventes resultados ni afirmes que existen "
        "pruebas que no aparecen en el código.",
        evidencia,
    )
    if pruebas.returncode:
        estado_real = (
            "ESTADO REAL: PRUEBAS FALLARON "
            f"(exit code {pruebas.returncode}). No se puede aprobar."
        )
    else:
        estado_real = "ESTADO REAL: PRUEBAS PASARON (exit code 0)."
    resultado_real = (
        f"RESULTADO REAL DE PRUEBAS:\n"
        f"Exit code: {pruebas.returncode}\n"
        f"stdout:\n{pruebas.stdout}\n"
        f"stderr:\n{pruebas.stderr}"
    )
    informe_final = (
        f"{estado_real}\n\n"
        f"{resultado_real}\n\n"
        "INFORME DEL MODELO (texto no autoritativo):\n"
        f"{informe}"
    )
    EVID.mkdir(exist_ok=True)
    (EVID / "03_revision.md").write_text(informe_final, encoding="utf-8")
    print("Exit code pruebas:", pruebas.returncode)
    print("Revise evidencias/03_revision.md")
    return pruebas.returncode


def main():
    modo = input("Modo (proponer/revisar): ").strip()
    if modo == "proponer":
        asyncio.run(proponer())
        return 0
    elif modo == "revisar":
        return asyncio.run(revisar())
    else:
        raise SystemExit("Modo inválido. Use proponer o revisar.")


if __name__ == "__main__":
    raise SystemExit(main())
