# Nuxt Lab

Version **0.10.0** · Nuxt UI **4.13.1**

Docker Compose playground for **Vue 3 + Vite + Nuxt UI**, **FastAPI**, and a persistent local AI stack with **Ollama**, **Open WebUI**, and **LibreChat**.

## Installation contract

The release archive contains **project content only**. It must not contain runtime wrapper directories such as `current/`, `data/`, or `release/`.

`update-cli` installs/synchronizes the project into the root `current/` directory. The resulting host layout is:

```text
ROOT/
├── .env                         # persistent local configuration
├── current/                     # active project, replaced by update-cli
│   ├── backend/
│   ├── frontend/
│   ├── librechat/
│   ├── scripts/
│   ├── docker-compose.yaml
│   ├── .env.example
│   ├── VERSION
│   ├── update-cli.yaml
│   └── justfile
├── data/                        # persistent runtime data
│   ├── app/
│   ├── ollama/
│   ├── openwebui/
│   ├── mongodb/
│   └── librechat/
└── release/                     # release history managed by update-cli
```

The ZIP itself therefore looks like:

```text
nuxt-lab/
├── backend/
├── frontend/
├── librechat/
├── scripts/
├── docker-compose.yaml
├── components.json
├── component-audit.json
├── .env.example
├── .gitignore
├── VERSION
├── update-cli.yaml
├── justfile
└── README.md
```

## Persistent data

The project uses:

```env
DATA_DIR=../data
```

Because `docker-compose.yaml` runs from `ROOT/current/`, `../data` resolves to `ROOT/data/`.

Persistent mounts:

| Service | Host path |
|---|---|
| Ollama | `ROOT/data/ollama/` |
| Open WebUI | `ROOT/data/openwebui/` |
| LibreChat MongoDB | `ROOT/data/mongodb/` |
| LibreChat images | `ROOT/data/librechat/images/` |
| LibreChat uploads | `ROOT/data/librechat/uploads/` |
| LibreChat logs | `ROOT/data/librechat/logs/` |
| Mail demo | `ROOT/data/app/mail/` |
| RAG knowledge base | `ROOT/data/app/rag/` |

Downloaded Ollama models and dynamic application data therefore survive a project update.

## Persistent `.env`

The release ships only `.env.example`. After update-cli has synced the release into `ROOT/current`, `scripts/sync_env.py` creates or updates:

```text
ROOT/.env
```

Existing custom values are preserved. New default keys are appended and `APP_VERSION` follows `current/VERSION`.

All Compose commands use:

```bash
docker compose --env-file ../.env -f docker-compose.yaml ...
```

## Setup

From `ROOT/current`:

```bash
u --setup --noui
```

or:

```bash
just setup
```

Setup performs:

```text
sync ROOT/.env
  ↓
check ROOT/data
  ↓
check for legacy local data or historical Docker named volumes without copying or modifying data
  ↓
audit Nuxt UI component demos
  ↓
docker compose config
  ↓
docker compose build
  ↓
docker compose up -d
  ↓
docker compose ps
```

Release rotation and synchronization to `ROOT/current` are intentionally left to `update-cli`; the application no longer contains its own release manager.

## Legacy migration check

Legacy storage is never migrated automatically. `python3 scripts/data_manager.py migration-check` only detects historical local `current/data` content or Docker named volumes such as `nuxtui-lab_ollama_data`. It reports whether a manual migration may be required and never copies, deletes, stops containers, or otherwise modifies data.

Manual check:

```bash
python3 scripts/data_manager.py check
python3 scripts/data_manager.py migration-check
```

## Stack

- Vue 3 + Vite + TypeScript
- Nuxt UI 4
- FastAPI
- Ollama + idempotent Ollama Init
- Open WebUI
- LibreChat + MongoDB
- Docker Compose

## Ports

The persistent `ROOT/.env` uses the `58000 + functional offset` convention:

| Topic | Port |
|---|---:|
| Nuxt Lab frontend | `58000` |
| Open WebUI | `58010` |
| LibreChat | `58020` |
| FastAPI | `58100` |
| MongoDB | `58200` |
| Ollama | `58434` |

The dashboard and side navigation obtain public service URLs from backend runtime configuration generated from `.env` rather than hardcoding ports.

## Ollama initialization

`ollama-init` checks `ollama list` first and pulls only missing bootstrap models. Additional models installed later remain untouched.

Default set:

```text
codellama:latest
deepseek-r1:latest
gemma3:1b
gemma3:4b
gemma4:e2b
gemma4:latest
llama3.2:1b
mistral-nemo:latest
mistral:latest
phi4-mini-reasoning:latest
phi4-mini:latest
phi4-reasoning:latest
qwen3.8:latest
```

## AI Assistant

`/apps/ai-assistant` is an Ollama-backed ChatGPT-style client with:

- all installed Ollama models discovered through `/api/tags`;
- model refresh;
- multiple browser-persisted conversations;
- streaming and non-streaming requests;
- native Ollama NDJSON chunk rendering;
- Stop Generation;
- raw live chunk diagnostics;
- token/evaluation metadata.

## Demo applications

Nuxt Lab includes:

- Operations Dashboard
- AI Assistant
- Knowledge Base
- Job Monitor
- Customer CRM
- Product Catalog
- Mail Client with multiple provider adapters
- RAG Assistant with document upload, SQLite/FTS5 retrieval and Ollama answers
- AI Research Studio
- Document Intelligence
- AI Data Analyst
- Agent Workflow Studio

The Operations Dashboard, AI Data Analyst and Agent Workflow Studio include animated SVG charts/diagrams and respect `prefers-reduced-motion`.

## Nuxt UI component catalog

The catalog contains 134 Nuxt UI 4.13.1 component pages and 8 composable pages. Every catalog entry has:

- an embedded interactive example;
- a **LiveDemo** button opening an isolated modal demo;
- official Nuxt UI documentation URL;
- corresponding GitHub v4 source URL;
- example source code;
- component audit coverage.

Run:

```bash
just component-audit
```

The generated audit matrix is `component-audit.json` inside the project/current release.

## Useful commands

Run these from `ROOT/current`:

```bash
just setup
just prepare
just data-check
just migration-check
just component-audit
just validate
just build
just install
just up
just down
just logs
just ps

just ai-up
just ai-logs
just ai-ps
just ai-test
just ollama-models

just frontend-install
just frontend-check
just frontend-build
just backend-pytest
```

## v0.9.6 — Vite TypeScript no-emit build fix

The frontend TypeScript project now sets `noEmit: true`. `vue-tsc -b` is used only for type-checking, while Vite remains responsible for emitting the production bundle. This makes `allowImportingTsExtensions: true` valid and fixes TS5096 during the Docker frontend build.

## v0.9.5 — Non-blocking Docker migration check

`migration-check` is now best-effort. If `docker volume ls` times out, Docker Desktop is still starting, or the Docker daemon is unavailable, the legacy named-volume check emits a warning and setup continues. The check remains read-only and never migrates or modifies persistent data.

## v0.6.5

- release ZIP now contains project content only;
- removed embedded `current/`, `data/`, and `release/` directories;
- removed internal `release_manager.py` and release snapshot task;
- all runtime commands now assume installation under `ROOT/current`;
- persistent environment moved to `ROOT/.env` via `../.env`;
- all Docker persistence remains at `${DATA_DIR:-../data}` = `ROOT/data`;
- component audit now runs directly against files in the active project directory;
- migration checks resolve `../data` directly from the installed project directory.


## v0.6.6

- Removed automatic legacy data migration from setup/update workflows.
- Added read-only `data_manager.py migration-check` detection for old `current/data` layouts and historical Docker named volumes.
- Returns `No legacy data migration required.` with exit code 0 when no legacy storage is detected.
- When legacy storage is found, reports the source and intended `ROOT/data` destination without copying or modifying anything.


## v0.6.7

- Removed automatic data migration from all normal setup, validate, up and AI-up paths.
- Added a fast read-only legacy migration check.
- Migration detection only reports legacy directories/volumes; it never copies or deletes data.


## v0.7.0 — Shared asynchronous AI jobs

Nuxt Lab now routes prompt-running UI samples and AI demo applications through a shared asynchronous Ollama job engine. The backend package `app.ai_jobs` owns job lifecycle, native chunk streaming, cancellation, phase tracking, runtime metrics and adaptive ETA history. Runtime statistics are persisted in `../data/app/ai-jobs/stats.json`.

The frontend module `src/modules/async-ai` provides typed job creation/streaming plus a shared composable. `AIJobStatusCard` renders inline status and `AIJobProgressModal` provides the reusable Nuxt UI modal. AI Assistant, RAG Assistant, Research Studio, Document Intelligence, Data Analyst, Agent Workflow Studio and the AI Chat component samples use this infrastructure.

AI Services now includes **Playground**, whose chat layout deliberately renders each turn as **Question → live status → Answer**, with the answer growing chunk by chunk. AI Assistant continues to support both streaming and non-streaming Ollama jobs.


## v0.7.1

- AI Playground model selector now expands to all available space before the progress/actions controls.
- Question and job status blocks use a flat, borderless presentation in the Playground.
- Ask Question textarea fills the complete prompt container width.


## AI provider administration (v0.7.6)

AI Services groups external interfaces below **UI**. **Providers** and **Models** are direct menu items below **AI Services**; the former Admin navigation layer has been removed.

The build exports NVIDIA CLI metadata with `nvidia-cli models --list --details --with-api-key --json --save ../config/nvidia-config.json` to persistent `../config/nvidia-config.json`. The export uses `--details --with-api-key`, so the persistent NVIDIA catalog contains the model details and credentials supplied by nvidia-cli. The backend mounts `../config` read-only and never returns API-key values to the browser.

Model administration uses a Nuxt UI table and reports `OK`, `NO APIKEY`, `NO NAME` or `NO URL` for every model. It supports check/test-prompt for Ollama and NVIDIA; Ollama models can additionally be pulled/installed locally.


## Playground Markdown and terminal progress (v0.7.7)
- AI Playground responses are rendered as safe Markdown while chunks arrive.
- Running job status is shown in a fixed bottom progress area only while a prompt is active.
- Completion is emitted before persistence of ETA statistics so the UI does not remain in a transient finalizing state after the answer is complete.


## v0.7.8 — Direct provider/model navigation and async model actions

- Moved **Providers** and **Models** directly below **AI Services** and removed the Admin submenu. Legacy `/ai/admin/...` routes redirect to the new locations.
- Model **Check** now opens the shared async progress modal immediately and runs `Reply with OK only.` as a streamed model job.
- Model **Run prompt** opens the same modal with an editable prompt field and explicit **Run prompt** action.
- The progress modal now shows the used prompt, execution steps, live metrics, streamed response, completion state and cancellation.
- NVIDIA model checks/prompts use the same async job manager through the OpenAI-compatible streaming endpoint; API keys remain runtime-only and are never included in job snapshots or browser responses.

## v0.7.9 — Ollama memory preflight

Model Check and Run Prompt now perform a conservative Ollama memory preflight before starting local inference. The preflight combines installed model size, Ollama loaded-model state, cgroup/procfs available memory and runtime/KV safety overhead. High-risk runs are blocked from automatic execution and can only be started explicitly with **Run anyway**. NVIDIA is marked as remote and does not consume local Ollama model memory. Ollama HTTP load failures are also translated into actionable model-load/OOM diagnostics instead of a generic HTTP 500 message.


## v0.7.10 — Dashboard browser shortcut

Added `just open` to open the Nuxt Lab dashboard in the system default browser. The URL is derived from persistent `../.env` using `PUBLIC_HOST` and `FRONTEND_PORT`, with macOS (`open`), Linux (`xdg-open`) and WSL/Windows (`powershell.exe`) support.



## v0.8.0 — update-cli setup performs full rebuild

- `update-cli setup` now runs `just rebuild` before showing service status.
- The setup path therefore performs `down -> clean -> build --no-cache -> up`.
- `just` is now a required command for update-cli setup instead of an optional dependency.

## v0.7.12 — Rebuild shortcut

Added `just rebuild` for a full Docker rebuild cycle:

```bash
just down
just clean
just build-no-cache
just up
```

`just build-no-cache` runs `docker compose build --no-cache`. `just clean` removes the project stack and orphan containers while preserving persistent `ROOT/data`.

## v0.8.0 — complete Nuxt UI documentation demo synchronization

- Fixed runtime demo-catalog loading: the generated catalog now lives at `backend/app/component-demos.json`, which is available inside the backend container.
- Added `scripts/sync_nuxt_ui_demos.py` to rescan every component page from the official Nuxt UI v4 documentation.
- Every `::component-example` and `::component-code` block is converted into a separate Nuxt Lab demo using its nearest documentation heading, matching the official “On this page” structure.
- `just sync-demos` refreshes the catalog explicitly.
- `just build`, `just build-no-cache`, `just rebuild`, and `update-cli setup` refresh the documentation demo catalog before the component audit/build.
- The component detail page now shows a right-side “On this page” demo index on wide screens.
- The bundled fallback snapshot covers all 130 catalog components and preserves 30 specialized interactive Table demos even when documentation sync is temporarily unavailable.



## v0.9.3 — strict demo audit adapter fix

- Fixes strict demo synchronization incorrectly treating `ADAPTER REQUIRED` as a fatal generated-source problem.
- Adapter-only examples remain visible with `ADAPTER REQUIRED` and use the safe catalog renderer.
- `--strict` now fails only for genuinely missing or broken generated source examples.

## v0.9.2 — resilient Nuxt UI demo synchronization

The demo synchronizer now prefers a single Nuxt UI v4 GitHub archive download, retries transient network failures, resolves example files by their actual archive path, and preserves the last known-good generated SFC snapshot when GitHub is temporarily unavailable. Strict mode only fails when neither the current source nor a cached generated SFC is available.


- Every synchronized `component-example` is downloaded from its official Nuxt UI v4 `.vue` Example Source and compiled by the local Vite build.
- `component-code` directives are converted into individual Vue SFCs using their documented props, models, casts and slots.
- Added `OfficialDemoRenderer` with `import.meta.glob` so source-backed demos execute their own generated component instead of the generic renderer.
- Added standalone Vue compatibility helpers for Nuxt docs examples (`useLazyFetch`, `useFetch`, `useAsyncData`, `$fetch`, routing helpers, etc.).
- Missing/unsupported official source is detected during strict docs sync instead of silently falling back to an unrelated demo.
- Component pages show a `Source backed` status for verified demos.
- Aligned Nuxt UI example dependencies with the current v4 documentation/runtime.

## v0.8.1 — source-faithful component examples

- Fixes Accordion documentation demos so each documented variant has its own live behavior instead of reusing the generic Accordion renderer.
- Implements the official `With drag and drop` pattern with `@vueuse/integrations/useSortable` and Sortable.js.
- Adds the documented Accordion usage variants, model-value, body/content/custom slots and Markdown demo.
- `sync_nuxt_ui_demos.py` now downloads the actual official `.vue` source for named `component-example` entries and stores that source in the demo catalog.
- The component audit verifies Accordion demo coverage and the drag-and-drop `useSortable` implementation.


## v0.9.4 — Component audit warning semantics

Aligned `scripts/component_audit.py` with the demo-sync runtime status model. `ADAPTER REQUIRED`, `SOURCE UNAVAILABLE`, and legacy `SOURCE MISSING` are audit warnings and no longer abort `just rebuild`. Fatal audit failures remain limited to genuinely broken generated demos (`GENERATION FAILED`, `BROKEN`, `NOT RUNNABLE`) or missing files for demos marked `SOURCE BACKED`.
## v0.9.7 — Vue/Vite source-demo build hardening

Fixed production frontend compilation after the full Nuxt UI demo sync. The build now runs Vite before vue-tsc so Nuxt UI's Vue-plugin auto-import declarations exist before type-checking. The demo synchronizer now imports `useSortable` from `@vueuse/integrations/useSortable`, rewrites `import.meta.client` for Vite, adds Vue type imports when needed, and excludes Nuxt-only or relative-helper examples from the static Vite graph by marking them `ADAPTER REQUIRED`. Generated documentation fixtures use `@ts-nocheck` so upstream inference-only diagnostics do not block the application build, while Vite still parses and bundles every source-backed demo.


## v0.10.0 — Nuxt UI 4.13.1 (December 2026)

- Updated the pinned dependency from 4.11.1 to 4.13.1 and aligned its demo dependencies. The npm lockfile is checked in; the Docker build uses npm ci.
- Complete pinned documentation inventory: 134 components, 1,176 example entries, 1,150 generated Vue previews. New: Chart (17), ChatAttachment (9), Toggle (6), ToggleGroup (10).
- Added a separate Composables section with all eight documented composables and interactive examples, including scroll shadows, guided tours and promise-based toast notifications.
- Updated ChatPrompt examples for file attachments, queued prompts and the rich editor. These are component demonstrations; existing Ollama/NVIDIA text-only requests are unchanged.
- Source-only examples are explicitly labeled; Nuxt Content/editor samples requiring a server-specific adapter are flagged instead of misrepresented as exact previews.
- Setup and rebuild verify the bundled snapshot offline. Explicitly run `just sync-demos` to fetch the same tagged source archive; `python3 scripts/sync_nuxt_ui_demos.py --archive /path/to/archive.zip --strict` uses a local release archive. Update the pinned npm dependency and regenerate together when adopting a new Nuxt UI release.
- The Vue production build and project typecheck are separate validations. New component metadata is mirrored into the backend; example payloads are stored by slug in `backend/app/component-demos/`.
- Nuxt UI upstream example code is MIT licensed; see NUXT-UI-LICENSE.md. Original upstream example links point to v4.13.1.

The root deployment contract (ROOT/current, ROOT/data, ROOT/config, ROOT/.env) remains unchanged. No automatic data migration is performed.
