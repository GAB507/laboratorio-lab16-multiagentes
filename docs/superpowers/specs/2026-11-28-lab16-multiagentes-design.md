# Diseño: Laboratorio 16 — flujo multiagente con MCP

## Intención

Completar el alcance obligatorio del PDF `DSaIA-Lab16.pdf` con el mínimo de código y mantener intacto el trabajo anterior de `laboratorio_jev`. El resultado será un gestor de tareas Python, evidencia reproducible y un PR con CI; no habrá despliegue a producción.

## Enfoques considerados

1. **Proyecto Lab16 aislado (recomendado):** crear `laboratorio_lab16/` con los archivos mínimos requeridos. Evita mezclar el código del Lab15 con el ejemplo inicial que exige el Lab16.
2. **Adaptar `laboratorio_jev/`:** reutiliza una carpeta existente, pero mezcla laboratorios, altera el trabajo previo y no parte limpiamente de la aplicación base pedida.

Se elige el proyecto aislado porque reduce riesgos y facilita entregar exactamente los archivos del Lab16.

## Alcance y comportamiento

- Cumplir los pasos obligatorios del PDF: línea base de aplicación/pruebas; rama base `main` y rama `feat/prioridad`; MCP de solo lectura; tres roles con traspaso mediante evidencias; aplicación manual y prueba del cambio; control de seguridad; `.gitignore` y CI; PR, check de Actions y evidencia de revisión; prueba negativa corregida; y paquete generado después del merge. El paso 9 (Inspector) y el reto del paso 32 son opcionales y se omiten.
- Crear `tareas.py` con `agregar(tareas, titulo, prioridad="media")`, valores aceptados `alta`, `media`, `baja`, rechazo de prioridad inválida con `ValueError`, y `filtrar_por_prioridad`; conservar `pendientes` y compatibilidad con llamadas antiguas a `agregar(tareas, titulo)`.
- Mantener las dos pruebas de línea base y añadir al menos tres: valor por defecto, prioridad inválida y filtro. Guardar evidencia de las pruebas antes y después.
- Crear `mcp_requisitos.py` con una herramienta MCP de solo lectura que entregue el requisito del PDF: “Agregar prioridad alta, media o baja; por defecto media. Rechazar otra prioridad con ValueError. Crear filtrar_por_prioridad(tareas, prioridad). Conservar agregar(tareas, titulo) y pendientes(tareas). Agregar pruebas válidas, inválidas y de regresión.” `multiagentes.py` obtendrá esa especificación por MCP y registrará los roles separados Planificador, Implementador y Revisor en `evidencias/01_plan.md`, `02_propuesta.md` y `03_revision.md`. El modelo será `qwen-coder-1.5b:latest`. El modelo solo produce texto; no modifica archivos, no decide comandos ni aplica commits/merge. El comando de pruebas del Revisor será fijo.
- Registrar una llamada MCP reproducible, ejecutar una prueba negativa temporal y conservar su fallo como evidencia; restaurar el código/pruebas correctos antes de entregar.
- Añadir `.gitignore`, dependencias y `.github/workflows/ci.yml`: pruebas en PR y push a `main`, empaquetado `paquete-lab` solo tras push a `main` con pruebas aprobadas.
- Crear informe editable y PDF con este encabezado centrado, reproduciendo literalmente los datos de `Entrega-Lab14.pdf`:

  > UNIVERSIDAD TECNOLÓGICA DE PANAMÁ  
  > FACULTAD DE INGENIERÍA DE SISTEMAS COMPUTACIONALES  
  > Facilitador: Regis Rivera  
  > Asignatura: Topicos Especiales 2  
  > Grupo: 1GS-242  
  > Estudiante: Gabriel Cubilla  
  > Cedula: 4-777-2220

  Actualizar únicamente el título del trabajo a Lab16. Incluir resultados observados, reflexión de máximo 200 palabras y una lista de evidencia pendiente de revisión/merge si aplica.
- Completar el checklist y preparar descripción del PR. Crear un repositorio GitHub privado `laboratorio-lab16-multiagentes` en la cuenta activa, publicar `main` y `feat/prioridad`, y abrir el PR contra `main`, si el nombre está disponible. No hacer merge: requiere revisión humana y decisión del estudiante.

## No objetivos y límites

- Omitir el reto opcional del cuarto agente Documentador y el staging.
- MCP Inspector es opcional; la llamada desde el cliente del proyecto será la evidencia funcional principal.
- No desplegar, no usar datos personales adicionales ni secretos reales, y no afirmar que hubo revisión humana, merge o artefacto si no ocurrieron.
- La aprobación cruzada y decisión de merge quedan a cargo del estudiante/pareja. El artefacto final de Actions depende del merge; si no se aprueba, se documentará honestamente como pendiente o bloqueado.
- El entorno tiene Python 3.12 y GitHub CLI autenticado; el paquete `ollama` está instalado. Ollama no estaba ejecutándose y falta `mcp`. El modelo se usará solo cuando Ollama esté accesible; no se inventarán trazas. Si no puede iniciarse el servicio o el modelo no está descargado, se dejarán las instrucciones y esa evidencia quedará pendiente del usuario.

## Decisiones para quien implemente

- Usar la API del SDK MCP disponible y probar la llamada local real; fijar las dependencias necesarias.
- Mantener el flujo simple, determinista donde corresponda y sin automatización de escritura por parte del LLM.
- No modificar el directorio `laboratorio_jev`.
- Si el repositorio GitHub indicado ya existe o la cuenta no permite crearlo, detener la acción remota y pedir al usuario un destino alternativo.

## Revisión del diseño

El revisor preguntó por los requisitos obligatorios, el texto del requisito MCP y la fuente del encabezado. Los tres puntos se resuelven directamente con `DSaIA-Lab16.pdf` y `Entrega-Lab14.pdf`; no quedan decisiones bloqueantes.
