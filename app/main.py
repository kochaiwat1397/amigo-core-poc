from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from app.core.bootstrap import build_runtime
from app.core.contracts import DecisionMemoryRecord, ExecutionTraceView

app = FastAPI(title="AmIgo Core PoC", version="0.1.0")
runtime = build_runtime()
trace_service = runtime.services.trace_service
decision_memory_service = runtime.services.decision_memory_service

default_use_case = runtime.default_use_case
app.mount("/static", StaticFiles(directory=str(default_use_case.static_root)), name="static")

for manifest in runtime.use_cases.values():
    if manifest.use_case_id != default_use_case.use_case_id:
        app.mount(f"/static/{manifest.use_case_id}", StaticFiles(directory=str(manifest.static_root)), name=f"{manifest.use_case_id}_static")
    app.include_router(manifest.router)


@app.get("/health")
def health() -> dict[str, object]:
    return {
        "status": "ok",
        "platform": runtime.platform.platform_id,
        "capability": default_use_case.capability.capability_id,
        "use_case_count": len(runtime.use_cases),
    }


@app.get("/catalog/use-cases")
def catalog_use_cases() -> dict[str, object]:
    return {
        "platform": runtime.platform,
        "use_cases": [
            {
                "plugin_id": manifest.plugin_id,
                "plugin_version": manifest.plugin_version,
                "use_case_id": manifest.use_case_id,
                "domain": manifest.domain,
                "capability": manifest.capability,
                "agent": manifest.agent,
                "skill_count": len(manifest.skills),
            }
            for manifest in runtime.use_cases.values()
        ],
    }


@app.get("/catalog/skills")
def catalog_skills(use_case: str | None = None) -> dict[str, object]:
    manifest = runtime.use_cases.get(use_case) if use_case else default_use_case
    if manifest is None:
        raise HTTPException(status_code=404, detail=f"Unknown use case: {use_case}")
    return {
        "platform": runtime.platform,
        "domain": manifest.domain,
        "capability": manifest.capability,
        "agent": manifest.agent,
        "skills": [skill.metadata for skill in manifest.skills],
    }


@app.get("/runs/{execution_run_id}", response_model=ExecutionTraceView)
def get_run(execution_run_id: str) -> ExecutionTraceView:
    try:
        return trace_service.view(execution_run_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=f"Run {execution_run_id} not found.") from exc


@app.get("/memory/decisions", response_model=list[DecisionMemoryRecord])
def list_decisions() -> list[DecisionMemoryRecord]:
    return decision_memory_service.list()


@app.get("/memory/decisions/{decision_id}", response_model=DecisionMemoryRecord)
def get_decision(decision_id: str) -> DecisionMemoryRecord:
    try:
        return decision_memory_service.get(decision_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=f"Decision record {decision_id} not found.") from exc
