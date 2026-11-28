import asyncio
from contextlib import redirect_stdout
from io import StringIO
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

import multiagentes


def respuesta_modelo(texto):
    return SimpleNamespace(message=SimpleNamespace(content=texto))


class TestMultiagentes(unittest.TestCase):
    def test_consultar_envia_rol_instruccion_y_modelo_seleccionado(self):
        with patch(
            "multiagentes._chat",
            return_value=respuesta_modelo("Plan"),
        ) as chat:
            resultado = multiagentes.consultar(
                "planificador",
                "Define criterios, no escribas código.",
                "Requisito MCP",
            )

        self.assertEqual(resultado, "Plan")
        self.assertEqual(
            chat.call_args.kwargs,
            {
                "model": "qwen-coder-1.5b:latest",
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "Rol: planificador\n"
                            "Define criterios, no escribas código."
                        ),
                    },
                    {"role": "user", "content": "Requisito MCP"},
                ],
            },
        )

    def test_proponer_guarda_texto_sin_modificar_codigo(self):
        codigo_original = Path("tareas.py").read_bytes()
        with tempfile.TemporaryDirectory() as temporal:
            carpeta_evidencias = Path(temporal)
            with (
                patch.object(multiagentes, "EVID", carpeta_evidencias),
                patch(
                    "multiagentes.leer_requisito",
                    new=AsyncMock(return_value="Requisito MCP"),
                ),
                patch(
                    "multiagentes._chat",
                    side_effect=[
                        respuesta_modelo("Plan separado"),
                        respuesta_modelo("Texto que parece código, no ejecutar"),
                    ],
                ) as chat,
            ):
                with redirect_stdout(StringIO()):
                    asyncio.run(multiagentes.proponer())

            self.assertEqual(
                (carpeta_evidencias / "01_plan.md").read_text(encoding="utf-8"),
                "Plan separado",
            )
            self.assertEqual(
                (carpeta_evidencias / "02_propuesta.md").read_text(
                    encoding="utf-8"
                ),
                "Texto que parece código, no ejecutar",
            )
            self.assertEqual(Path("tareas.py").read_bytes(), codigo_original)
            roles = [
                llamada.kwargs["messages"][0]["content"]
                for llamada in chat.call_args_list
            ]
            self.assertIn("Rol: planificador", roles[0])
            self.assertIn("no incluyas bloques de código", roles[0])
            self.assertIn("exactamente cinco puntos", roles[0])
            self.assertIn("valor por defecto media", roles[0])
            self.assertIn("Rol: implementador", roles[1])
            self.assertIn("tests/test_tareas.py", roles[1])
            self.assertIn("test_prioridad_por_defecto", roles[1])
            self.assertIn("agregar(tareas, titulo) con dos argumentos", roles[1])
            self.assertIn("Plan separado", chat.call_args_list[1].kwargs["messages"][1]["content"])

    def test_revisar_ejecuta_solo_pruebas_fijas_y_transmite_fallo(self):
        fallo = subprocess.CompletedProcess(
            args=[],
            returncode=1,
            stdout="FAILED (failures=1)",
            stderr="AssertionError: prioridad inválida",
        )
        with tempfile.TemporaryDirectory() as temporal:
            carpeta_evidencias = Path(temporal)
            with (
                patch.object(multiagentes, "EVID", carpeta_evidencias),
                patch(
                    "multiagentes.leer_requisito",
                    new=AsyncMock(return_value="Requisito MCP"),
                ),
                patch("multiagentes.subprocess.run", return_value=fallo) as ejecutar,
                patch(
                    "multiagentes.consultar",
                    return_value="Todas las pruebas pasaron.",
                ) as consultar,
            ):
                with redirect_stdout(StringIO()):
                    estado = asyncio.run(multiagentes.revisar())

            ejecutar.assert_called_once_with(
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
            self.assertEqual(consultar.call_args.args[0], "revisor")
            instruccion_revisor = consultar.call_args.args[1]
            self.assertIn("exit code de las pruebas", instruccion_revisor)
            self.assertIn("no inventes resultados", instruccion_revisor)
            entrada_revisor = consultar.call_args.args[2]
            self.assertIn("Exit code: 1", entrada_revisor)
            self.assertIn("FAILED (failures=1)", entrada_revisor)
            self.assertIn("AssertionError: prioridad inválida", entrada_revisor)
            self.assertEqual(estado, 1)
            informe = (carpeta_evidencias / "03_revision.md").read_text(
                encoding="utf-8"
            )
            self.assertTrue(
                informe.startswith("ESTADO REAL: PRUEBAS FALLARON (exit code 1).")
            )
            self.assertIn("INFORME DEL MODELO", informe)
            self.assertIn("Todas las pruebas pasaron.", informe)

    def test_main_propaga_codigo_fallido_de_revision(self):
        def ejecutar_coroutine(coroutine):
            coroutine.close()
            return 1

        with (
            patch("builtins.input", return_value="revisar"),
            patch("multiagentes.asyncio.run", side_effect=ejecutar_coroutine),
        ):
            self.assertEqual(multiagentes.main(), 1)


if __name__ == "__main__":
    unittest.main()
