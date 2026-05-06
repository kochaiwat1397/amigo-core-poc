from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from app.core.bootstrap import build_runtime
from app.core.contracts import DecisionMemoryRecord, ExecutionTraceView

app = FastAPI(title="AmIgo Core PoC", version="0.1.0")
runtime = build_runtime()
trace_service = runtime.services.trace_service
decision_memory_service = runtime.services.decision_memory_service

for manifest in runtime.use_cases.values():
    app.mount(f"/static/{manifest.use_case_id}", StaticFiles(directory=str(manifest.static_root)), name=f"{manifest.use_case_id}_static")
    app.include_router(manifest.router)


@app.get("/health")
def health() -> dict[str, object]:
    default_use_case = runtime.default_use_case
    return {
        "status": "ok",
        "platform": runtime.platform.platform_id,
        "capability": default_use_case.capability.capability_id,
        "use_case_count": len(runtime.use_cases),
    }


@app.get("/catalog/skills")
def catalog_skills() -> dict[str, object]:
    default_use_case = runtime.default_use_case
    return {
        "platform": runtime.platform,
        "domain": default_use_case.domain,
        "capability": default_use_case.capability,
        "agent": default_use_case.agent,
        "skills": [skill.metadata for skill in default_use_case.skills],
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
