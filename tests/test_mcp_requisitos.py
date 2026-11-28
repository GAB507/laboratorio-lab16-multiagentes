import asyncio
import importlib.util
import unittest
from types import SimpleNamespace

import mcp_requisitos


REQUISITO_ESPERADO = (
    "Agregar prioridad alta, media o baja; por defecto media. "
    "Rechazar otra prioridad con ValueError. "
    "Crear filtrar_por_prioridad(tareas, prioridad). "
    "Conservar agregar(tareas, titulo) y pendientes(tareas). "
    "Agregar pruebas válidas, inválidas y de regresión."
)


class TestMCPRequisitos(unittest.TestCase):
    def test_requisito_autorizado_es_exactamente_el_del_laboratorio(self):
        self.assertEqual(mcp_requisitos.requisito_prioridad(), REQUISITO_ESPERADO)

    def test_resultado_mcp_con_error_se_rechaza(self):
        resultado = SimpleNamespace(is_error=True, content=[])

        with self.assertRaisesRegex(RuntimeError, "Falló la herramienta MCP"):
            mcp_requisitos.extraer_texto(resultado)

    def test_resultado_mcp_sin_texto_se_rechaza(self):
        resultado = SimpleNamespace(is_error=False, content=[])

        with self.assertRaisesRegex(RuntimeError, "no devolvió texto"):
            mcp_requisitos.extraer_texto(resultado)

    @unittest.skipUnless(
        importlib.util.find_spec("mcp"),
        "El SDK MCP solo se necesita para la prueba de integración local.",
    )
    def test_cliente_llama_herramienta_mcp_en_memoria(self):
        requisito = asyncio.run(mcp_requisitos.leer_requisito())

        self.assertEqual(requisito, REQUISITO_ESPERADO)


if __name__ == "__main__":
    unittest.main()
