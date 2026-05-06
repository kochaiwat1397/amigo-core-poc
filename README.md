# AmIgo Core PoC

AmIgo Core is a governed enterprise intelligence kernel. This PoC turns the architecture in `docs/` into a runnable backend that demonstrates governance, skill orchestration, traceability, and decision memory for one sample workflow: **Executive Decision Briefing**.

## What This PoC Proves

- governed skill orchestration rather than ad hoc prompting
- autonomy enforcement with `L0-L1` allowed and `L2-L4` blocked
- policy checks before execution
- file-backed execution trace records
- file-backed decision memory records
- mock-first model abstraction that is ready for a future OpenAI gateway

## Architecture Map

```mermaid
flowchart LR
    A[Request] --> B[Governance]
    B --> C[Skill Orchestrator]
    C --> D[Skills]
    D --> E[Trace]
    E --> F[Decision Memory]
    F --> G[Response]
```

## Project Layout

```text
app/
  core/         shared runtime, contracts, governance, trace, memory, registries
  use_cases/    manifest-driven domain packages layered on top of the core
  models/       compatibility export layer for older imports
  services/     compatibility export layer for older service imports
  skills/       compatibility export layer for older skill imports
  storage/      JSON persistence helpers
skills/         repository-level atomic skill catalog
data/
  runs/         generated execution traces
  memory/       generated decision memory records
tests/
docs/
```

Current modular split:

- `app/core/*` owns the governed runtime and shared contracts
- `app/use_cases/executive_briefing/*` owns routes, request/response contracts, fixtures, UI, and skill composition for that workflow
- `app/use_cases/<name>/__init__.py` now exports `register()` so each use case can behave like a plugin package
- `app/core/registry/plugins.py` loads use cases from local module registration now and Python entry points later
- `skills/<skill-name>/` owns each atomic skill with:
  - `SKILL.md`
  - `scripts/handler.py`
  - `references/`
  - `assets/`
- new use cases should follow the same package pattern and register through a manifest instead of modifying the core directly

## Core And Use-Case Repo Split Path

The runtime is now structured so `amigo-core` can be separated from use-case repos later without changing the execution model:

- core owns the plugin contract, governance, trace, memory, orchestration, and model routing
- each use case exposes `register()` and returns plugin metadata plus a manifest builder
- the loader supports:
  - local module registration through `LOCAL_USE_CASE_PLUGIN_MODULES`
  - package discovery through Python entry points in the `amigo.use_case_plugins` group

That means a future external use-case repo can be installed into the core environment and discovered the same way as local use cases.

## Step-by-Step Setup

### 1. Create the environment

```bash
cd /Users/kochaiwat/Documents/Codex/AmIgo
uv venv
source .venv/bin/activate
uv pip install -e ".[dev]"
```

If you prefer plain `pip`, the equivalent is:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### 2. Run the API

```bash
uvicorn app.main:app --reload
```

Open the docs at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).
Open the visual demo at [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

### 3. Call the Executive Briefing workflow

```bash
curl -X POST http://127.0.0.1:8000/runs/executive-briefing \
  -H "Content-Type: application/json" \
  -d '{
    "role": "cfo",
    "requested_autonomy_level": "L0",
    "case_summary": "Review whether the Q3 capex package should proceed under current market conditions.",
    "requested_provider": "mock"
  }'
```

The response separates:

- evidence
- interpretation
- assumptions
- risks
- recommended action
- autonomy decision
- policy results
- trace reference

If you want a guided demo instead of raw API calls, use the browser UI at `/`. It submits the same request, then renders:

- governance outcome
- evidence cards
- recommendation and rationale
- trace metrics
- recent decision memory entries

### 4. Inspect traces and memory

List decision memory:

```bash
curl http://127.0.0.1:8000/memory/decisions
```

Inspect a run:

```bash
curl http://127.0.0.1:8000/runs/<execution_run_id>
```

Generated artifacts are stored in:

- `data/runs/`
- `data/memory/`

## Request Flow

1. `POST /runs/executive-briefing` receives the case summary, role, autonomy, and provider.
2. `AutonomyService` checks whether the requested autonomy level is inside the PoC guardrail.
3. `PolicyService` validates role, provider, and requested skills.
4. The executive briefing manifest registers its skills and routes with the shared runtime.
5. The shared orchestration engine runs the skill sequence:
   `retrieve_kpi_context -> retrieve_policy_context -> retrieve_prior_precedents -> summarize_evidence -> compare_options -> generate_decision_brief -> write_decision_rationale`
6. `TraceService` records skill/tool/knowledge access lineage.
7. `DecisionMemoryService` writes the final decision rationale into memory storage.
8. The API returns a structured executive recommendation with links back to trace and memory.

## Mock-First Model Design

The PoC defaults to `MockModelGateway`. This keeps the run deterministic and cheap while preserving the internal interface for a future live provider.

To add a live provider later:

1. implement `OpenAIModelGateway.generate`
2. add provider selection in `app/core/runtime.py`
3. move prompt templates into a dedicated module
4. add policy rules for model/provider eligibility by capability

`.env.example` already includes placeholder settings for that future step.

## Tests

Run the test suite with:

```bash
pytest
```

The tests cover:

- health endpoint
- skill catalog
- successful `L0` and `L1` runs
- rejection of `L2+`
- policy failure handling
- trace persistence
- decision memory persistence
- deterministic mock behavior

## Git and GitHub

### Initialize local git

```bash
git init
git add .
git commit -m "Initial AmIgo Core PoC scaffold"
```

Suggested next commit sequence:

1. `Add governance kernel and domain models`
2. `Add skill orchestrator and mock model gateway`
3. `Add executive briefing workflow and decision memory`
4. `Add tests and documentation`

### Publish to GitHub

`gh` is not installed in this environment, so the clean path is:

1. create an empty GitHub repository, for example `amigo-core-poc`
2. copy the repository URL
3. connect the local repo:

```bash
git remote add origin <repo-url>
git branch -M main
git push -u origin main
```

If you want browser-based review even when working solo, use short-lived feature branches and open pull requests into `main`.
