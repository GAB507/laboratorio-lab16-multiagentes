# Entrega — Laboratorio 16

## Checklist de archivos y evidencias

- [x] Gestor de tareas con prioridades: `tareas.py`
- [x] Pruebas base, prioridad, filtro, MCP y agentes: `tests/`
- [x] Herramienta MCP de solo lectura: `mcp_requisitos.py`
- [x] Orquestador de tres roles: `multiagentes.py`
- [x] Workflow de CI y empaquetado: `.github/workflows/ci.yml`
- [x] Trazas del Planificador, Implementador y Revisor: `evidencias/01_plan.md`, `02_propuesta.md`, `03_revision.md`
- [x] Evidencia MCP, pruebas antes/después y prueba de rechazo: `evidencias/`
- [x] Suite final: 18/18 pruebas locales; runner sin MCP: 18 descubiertas, 1 integración omitida.
- [x] Control de seguridad: `evidencias/control_seguridad.txt`
- [x] Informe PDF y fuente editable con encabezado del Lab14: `Informe_Lab16.pdf` y `Informe_Lab16.html`
- [x] Reflexión de menos de 200 palabras en el informe

## Estado de GitHub

- Repositorio privado: [laboratorio-lab16-multiagentes](https://github.com/GAB507/laboratorio-lab16-multiagentes).
- PR `feat/prioridad` → `main`: [PR #1](https://github.com/GAB507/laboratorio-lab16-multiagentes/pull/1), abierto.
- Check del último commit publicado antes de estas correcciones: [run 46170961309](https://github.com/GAB507/laboratorio-lab16-multiagentes/actions/runs/46170961309), `test` pasó y `delivery` se omitió correctamente por ser evento PR. Las correcciones locales requieren un nuevo check.
- Revisión cruzada y decisión de merge: responsabilidad del estudiante/pareja.
- Protección de `main`: no disponible para este repositorio privado bajo el plan actual de GitHub; realizar revisión manual antes de cualquier merge.
- Artefacto `paquete-lab`: se produce solo después de un merge/push aprobado a `main`; no equivale a despliegue.

## Nota sobre las trazas de IA

Las sugerencias de `qwen-coder-1.5b:latest` se conservaron como evidencia sin aplicarlas automáticamente. La propuesta omitió parte de las pruebas requeridas y el plan incluyó fragmentos de código; el Revisor fue genérico. El código final se contrastó con el requisito MCP y con las pruebas ejecutadas.
