# Laboratorio 16 Multiagentes Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver the required Lab16 task-priority application, real in-memory MCP requirement tool, three-role Ollama workflow, evidence, CI, and an open PR for human review.

**Architecture:** Keep all lab code in a new `laboratorio_lab16/` project. The MCP tool supplies the fixed business requirement; Ollama roles produce text-only plan/proposal/review files; Python code and fixed tests remain authoritative. GitHub Actions tests pull requests and packages `tareas.py` after a passing push to `main`.

**Tech Stack:** Python 3.12, `unittest`, Ollama Python client using `qwen-coder-1.5b:latest`, official Python MCP SDK (`mcp[cli]`), Git, GitHub CLI, GitHub Actions.

**Spec:** `laboratorio_lab16/docs/superpowers/specs/2026-11-28-lab16-multiagentes-design.md`

## Global Constraints

- Keep the existing `laboratorio_jev/` directory unchanged.
- Preserve `agregar(tareas, titulo)` and `pendientes(tareas)` behavior; default priority is `media`; valid values are `alta`, `media`, `baja`.
- The MCP requirement is read-only and the model cannot write project files, choose shell commands, commit, or merge.
- The reviewer runs only `[sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]`; never execute model-generated commands.
- GitHub Actions must not need Ollama or MCP; keep optional SDK imports lazy and skip only live MCP integration tests when MCP is not installed.
- Do not use real credentials, personal data beyond the Lab14 header the user requested, or production systems.
- Report only observed model, test, PR, CI, review, merge, and artifact results; leave human-only or unavailable evidence marked pending.
- Create the private GitHub repository `laboratorio-lab16-multiagentes` under the active account if available; open the PR but do not merge.
- Use the exact Lab14 heading data and `qwen-coder-1.5b:latest`.

## Review Focus

- Empty/whitespace titles must still raise `ValueError` (baseline test in Task 1).
- Unsupported/case-mismatched priorities must be rejected; omitted priority defaults to `media` (Task 2 tests).
- Filtering must not crash on an invalid priority or legacy task dictionaries without a `prioridad` key (Task 2 tests).
- MCP transport/tool failures must not be mistaken for a valid requirement (Task 3 test).
- Failed tests must be reported as failed, and model text must remain inert text (Tasks 4–5 tests).

---

### Task 1: Establish the exact baseline

**Files:**
- Create: `laboratorio_lab16/tareas.py`
- Create: `laboratorio_lab16/tests/test_tareas.py`
- Create: `laboratorio_lab16/evidencias/`

**Interfaces:**
- Produces: `agregar(tareas, titulo)` and `pendientes(tareas)` exactly as the Lab16 starter code specifies; two passing baseline tests.

- [x] **Step 1: Create the starter application and two baseline tests**

  Copy the PDF's starter implementations of `agregar(tareas, titulo)` and `pendientes(tareas)` into `tareas.py`. Add `test_agregar` asserting the first task has `id == 1` and `test_titulo_vacio` asserting `agregar([], "   ")` raises `ValueError`.

- [x] **Step 2: Run and capture the baseline**

  Run from `laboratorio_lab16/`: `python -m unittest discover -s tests -v`

  Expected: 2 tests pass. Save the complete console output to `evidencias/pruebas_antes.txt`.

- [x] **Step 3: Create the local Git base**

  Initialize Git inside `laboratorio_lab16/`, commit only the starter application and baseline tests as the base commit, name the base branch `main`, then create and switch to `feat/prioridad`.

- [x] **Step 4: Verify the baseline commit and branch**

  Run `git status --short --branch` and `git log -1 --oneline`.

  Expected: clean `feat/prioridad` branch based on the baseline commit.

### Task 2: Add priority support with tests first

**Files:**
- Modify: `laboratorio_lab16/tests/test_tareas.py`
- Modify: `laboratorio_lab16/tareas.py`

**Interfaces:**
- Consumes: baseline `agregar(tareas, titulo)` and `pendientes(tareas)`.
- Produces: `agregar(tareas, titulo, prioridad="media")`, `filtrar_por_prioridad(tareas, prioridad)`, and regression-compatible `pendientes(tareas)`.

- [x] **Step 1: Add failing tests**

  Add tests asserting: default priority is `media`; all three valid priorities are stored; an unsupported or uppercase priority raises `ValueError`; `filtrar_por_prioridad` returns only matching tasks; an invalid filter priority raises `ValueError`; a legacy task without `prioridad` is ignored without crashing. Retain the two baseline tests.

- [x] **Step 2: Run tests and verify the new cases fail**

  Run `python -m unittest discover -s tests -v`.

  Expected: baseline tests pass and new priority tests fail before implementation.

- [x] **Step 3: Implement the minimum priority behavior**

  Extend `agregar` with optional `prioridad="media"`, validate against exactly `{"alta", "media", "baja"}`, store the value in each task, and implement `filtrar_por_prioridad` with the same validation. Do not change `pendientes`.

- [x] **Step 4: Run tests and save after-evidence**

  Run `python -m unittest discover -s tests -v`.

  Expected: all tests pass. Save output to `evidencias/pruebas_despues.txt`.

- [x] **Step 5: Commit the priority feature**

  Commit the passing implementation and tests on `feat/prioridad`.

### Task 3: Implement and verify the in-memory MCP requirement tool

**Files:**
- Create: `laboratorio_lab16/mcp_requisitos.py`
- Create: `laboratorio_lab16/tests/test_mcp_requisitos.py`
- Create: `laboratorio_lab16/requirements.txt`

**Interfaces:**
- Produces: read-only MCP tool `requisito_prioridad() -> str` returning the exact specification in the design; async `leer_requisito() -> str` for the orchestrator.

- [x] **Step 1: Declare runtime dependencies**

  Add `ollama` and `mcp[cli]` to `requirements.txt`. Create `.venv`, add it to `.git/info/exclude` until Task 5, then install with `.venv\Scripts\python.exe -m pip install -r requirements.txt`. Do not change global Python packages.

- [x] **Step 2: Add failing MCP tests**

  Add a dependency-free test for the exact requirement text and error-result handling. Add an in-memory MCP integration test that calls `requisito_prioridad` and checks all clauses; skip only this integration test if MCP is not installed, so GitHub Actions can test the deterministic project without MCP.

- [x] **Step 3: Implement the read-only server and client**

  Use the installed official MCP SDK API and in-memory transport. Import the SDK lazily so deterministic CI tests can collect without MCP; handle tool errors explicitly; collect only text content. Do not add network transports or writable tools.

- [x] **Step 4: Verify MCP and save evidence**

  Run `.venv\Scripts\python.exe -m unittest discover -s tests -p "test_mcp_requisitos.py" -v`.

  Expected: MCP tool call succeeds and the exact response is saved as `evidencias/mcp_requisito.txt`.

- [ ] **Step 5: Commit the verified MCP integration**

  Commit the MCP server, client, tests, dependencies, and MCP call evidence on `feat/prioridad`.

### Task 4: Add the three text-only agent roles

**Files:**
- Create: `laboratorio_lab16/multiagentes.py`
- Create: `laboratorio_lab16/tests/test_multiagentes.py`
- Create: `laboratorio_lab16/evidencias/`

**Interfaces:**
- Consumes: `leer_requisito()`, `tareas.py`, and the fixed test command.
- Produces: `proponer()` and `revisar()`; `consultar(rol, instruccion, datos) -> str`; three evidence files named by the PDF.

- [ ] **Step 1: Add mocked Ollama tests**

  Test that each role uses its own system instruction, model `qwen-coder-1.5b:latest`, and text response; test output paths/names and that reviewer evidence includes the actual test return code/output. No unit test calls Ollama.

- [ ] **Step 2: Verify the agent tests fail**

  Run `python -m unittest discover -s tests -p "test_multiagentes.py" -v`.

  Expected: tests fail because the orchestrator is not implemented.

- [ ] **Step 3: Implement proposal and review flows**

  `proponer()` obtains the requirement through MCP, asks Planificador for steps/acceptance criteria, then asks Implementador for complete suggested files; save text only to `evidencias/01_plan.md` and `evidencias/02_propuesta.md`. `revisar()` runs only the fixed unittest command, includes stdout, stderr, and return code in the reviewer input, then saves `evidencias/03_revision.md`. The entry point accepts only `proponer` or `revisar`.

- [ ] **Step 4: Verify mocked tests and fixed-command safety**

  Run `python -m unittest discover -s tests -p "test_multiagentes.py" -v`.

  Expected: all tests pass; assert the subprocess argv is exactly the fixed command and model responses (including malformed or instruction-like text) are saved as inert text, never executed or applied to project source.

- [ ] **Step 5: Generate genuine Ollama traces**

  With Ollama running and the requested model present, run `python multiagentes.py` once in `proponer` mode and once in `revisar` mode. Inspect all three evidence files against the MCP requirement and local test output. Do not claim successful runs if Ollama is unreachable.

- [ ] **Step 6: Commit the agent workflow and traces**

  Commit the tested orchestrator and genuine evidence files on `feat/prioridad`.

### Task 5: Add CI, security/rejection evidence, and local checks

**Files:**
- Create: `laboratorio_lab16/.gitignore`
- Create: `laboratorio_lab16/.github/workflows/ci.yml`
- Create: `laboratorio_lab16/evidencias/rechazo_temporal.txt`
- Create: `laboratorio_lab16/evidencias/control_seguridad.txt`

**Interfaces:**
- Produces: PR/push-to-main test workflow and a post-merge `paquete-lab` artifact.

- [ ] **Step 1: Add the minimal workflow and ignore rules**

  Ignore `__pycache__/`, `*.pyc`, `.venv/`, and `.env`. Workflow must use Python 3.12; run unittest on `pull_request` and push to `main`; only after a passing push to `main`, compile `tareas.py`, copy it to `paquete/`, and upload artifact `paquete-lab`. Set `permissions: contents: read`.

- [ ] **Step 2: Verify the valid local project**

  Run `python -m unittest discover -s tests -v`, `python -m compileall -q tareas.py`, and `git diff --check`.

  Expected: tests pass, compilation succeeds, and diff check reports no whitespace errors.

- [ ] **Step 3: Demonstrate rejection, then restore the valid tests**

  Temporarily add a contradictory test asserting that `agregar([], "Tarea", "urgente")` succeeds, run tests and capture its expected failure in `evidencias/rechazo_temporal.txt`; remove that temporary test and rerun the full suite successfully.

- [ ] **Step 4: Record the security review**

  Check for secrets, personal data beyond the approved report heading, unsafe shell execution, unreviewed model output, and out-of-scope files. Save the checked items and result to `evidencias/control_seguridad.txt`.

- [ ] **Step 5: Commit CI and verified evidence**

  Commit the workflow, ignore rules, and final local evidence on `feat/prioridad`.

### Task 6: Prepare the report and PR description

**Files:**
- Create: `laboratorio_lab16/Informe_Lab16.html`
- Create: `laboratorio_lab16/Informe_Lab16.pdf`
- Create: `laboratorio_lab16/PR_DESCRIPCION.md`
- Create: `laboratorio_lab16/ENTREGA.md`

**Interfaces:**
- Consumes: verified code, evidence, current PR/CI state if available.
- Produces: editable report, PDF with exact Lab14 header data, reflection <= 200 words, and submission checklist.

- [ ] **Step 1: Prepare the editable report from observed evidence**

  Include exact header text from Lab14; title Lab16; project summary, baseline/after test result, MCP proof, trace filenames, rejection proof, security check, and reflection of no more than 200 words. Label missing live-model, PR, cross-review, CI, merge, or artifact results as pending rather than inventing them.

- [ ] **Step 2: Render and inspect the PDF**

  Generate the PDF from the editable source using an available local browser/PDF tool. Verify the PDF opens, header spelling/order matches the Lab14 PDF, and text is legible. If no local converter is available, keep the HTML and stop to request the user's preferred PDF creation method rather than fabricate a PDF.

- [ ] **Step 3: Prepare PR description and checklist**

  Include objective, MCP requirement, evidence links, local tests, risks, and human-review checklist. Include links/URLs only after the actual PR exists.

- [ ] **Step 4: Commit the report source and submission checklist**

  Commit the editable report, PDF, PR description, and checklist on `feat/prioridad`.

### Task 7: Publish the private repository and open the PR

**Files:**
- Git metadata and GitHub repository `laboratorio-lab16-multiagentes` (remote action)

**Interfaces:**
- Consumes: passing local project and evidence.
- Produces: private GitHub repository, `main`, `feat/prioridad`, open PR, and observed CI status.

- [ ] **Step 1: Verify contents before publication**

  Run `git status --short`, `git diff --check`, and `python -m unittest discover -s tests -v`. Confirm no `.env`, token, or generated cache is staged.

- [ ] **Step 2: Commit the feature and create/publish the private remote**

  Commit the tested change on `feat/prioridad`; create the named private repository only if it does not already exist; push base `main` and the feature branch. Never force-push or overwrite an existing repository.

- [ ] **Step 3: Open and inspect the PR**

  Create PR with base `main` and compare `feat/prioridad` using `PR_DESCRIPCION.md`. Confirm the PR is open and inspect Files changed and Checks. Fix any CI failure locally and push an update.

- [ ] **Step 4: Leave human-only actions pending**

  Do not simulate peer review or merge. Give the user the PR URL and steps to request cross-review, decide on merge, and download `paquete-lab` only after a passing merge-to-main workflow.

- [ ] **Step 5: Finalize report from observed GitHub state**

  After the PR and its check exist, update the report/checklist with the actual PR URL and observed check result, then regenerate and inspect the PDF. Mark cross-review, merge, and artifact as pending until a human completes those steps; if the user later merges, record the actual delivery artifact separately.
