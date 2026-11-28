# PR: Agregar prioridad y flujo multiagente

## Objetivo

Agregar prioridades `alta`, `media` y `baja` al gestor de tareas, manteniendo su API anterior. El flujo obtiene el requisito con MCP y registra las propuestas de tres roles sin aplicar código automáticamente.

## Requisito recibido por MCP

“Agregar prioridad alta, media o baja; por defecto media. Rechazar otra prioridad con ValueError. Crear filtrar_por_prioridad(tareas, prioridad). Conservar agregar(tareas, titulo) y pendientes(tareas). Agregar pruebas válidas, inválidas y de regresión.”

## Evidencias

- Llamada MCP: [evidencias/mcp_requisito.txt](evidencias/mcp_requisito.txt)
- Planificador: [evidencias/01_plan.md](evidencias/01_plan.md)
- Implementador: [evidencias/02_propuesta.md](evidencias/02_propuesta.md)
- Revisor: [evidencias/03_revision.md](evidencias/03_revision.md)
- Línea base: [evidencias/pruebas_antes.txt](evidencias/pruebas_antes.txt)
- Pruebas finales locales: [evidencias/pruebas_completas.txt](evidencias/pruebas_completas.txt)
- Pruebas sin SDK MCP (equivalentes al runner): [evidencias/pruebas_ci_local.txt](evidencias/pruebas_ci_local.txt)
- Rechazo de prioridad inválida: [evidencias/rechazo_temporal.txt](evidencias/rechazo_temporal.txt)
- Seguridad: [evidencias/control_seguridad.txt](evidencias/control_seguridad.txt)

## Pruebas

- `python -m unittest discover -s tests -v` — 18 pruebas aprobadas con las dependencias locales.
- Ejecución con Python del sistema sin MCP — 18 pruebas descubiertas; 17 aprobadas y se omite la integración MCP porque el runner no requiere ese SDK.
- `python -m compileall -q tareas.py mcp_requisitos.py multiagentes.py` — correcto.
- `git diff --check` del árbol local — correcto. La comparación del PR conserva espacios finales en `01_plan.md` y `02_propuesta.md` para no alterar las trazas originales del LLM.

## Seguridad y riesgos

- MCP es de solo lectura y en memoria; las salidas del LLM son texto y no se ejecutan.
- El modelo local produjo sugerencias incompletas; se verificaron contra las pruebas y no se aplicaron automáticamente.
- Actions tiene `contents: read`; el job `delivery` solo empaqueta luego de un push aprobado a `main`. No hay despliegue.
- El plan de GitHub no permite configurar protección de `main` para este repositorio privado; se requiere disciplina de revisión humana y no se hará merge automáticamente.

## Revisión humana

- [x] Cambio limitado al requisito y sin credenciales.
- [x] Pruebas locales y control negativo observados.
- [ ] Revisión cruzada por otra persona.
- [ ] Aprobación humana y merge a `main`.
- [x] Check del último commit publicado antes de estas correcciones: [run 46170961309](https://github.com/GAB507/laboratorio-lab16-multiagentes/actions/runs/46170961309) (`test` pasó; `delivery` omitido en el evento PR). El commit con las correcciones requiere un nuevo check.
- [ ] Descargar `paquete-lab` después del merge.

**Repositorio base:** `main`
**Rama de cambios:** `feat/prioridad`
**URL del PR:** https://github.com/GAB507/laboratorio-lab16-multiagentes/pull/1
