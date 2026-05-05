from __future__ import annotations

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.core.bootstrap import build_orchestrator
from app.core.settings import AGENT_ID, CAPABILITY_ID, DOMAIN_ID, PLATFORM_ID, ROOT_DIR
from app.models.schemas import Agent, Capability, DecisionMemoryRecord, Domain, ExecutiveBriefingRequest, ExecutiveBriefingResponse, ExecutionTraceView, Platform
from app.services.decision_memory import DecisionMemoryService
from app.services.trace import TraceService

app = FastAPI(title="AmIgo Core PoC", version="0.1.0")
templates = Jinja2Templates(directory=str(ROOT_DIR / "app" / "templates"))
app.mount("/static", StaticFiles(directory=str(ROOT_DIR / "app" / "static")), name="static")

trace_service = TraceService()
decision_memory_service = DecisionMemoryService()
orchestrator = build_orchestrator()

platform = Platform(
    platform_id=PLATFORM_ID,
    name="AmIgo Core",
    version="0.1.0",
    description="Enterprise intelligence kernel proof of concept.",
    status="active",
)
domain = Domain(
    domain_id=DOMAIN_ID,
    platform_id=PLATFORM_ID,
    name="Strategy",
    description="Cross-functional executive decision support.",
    owner_role="strategy_lead",
    status="active",
)
capability = Capability(
    capability_id=CAPABILITY_ID,
    domain_id=DOMAIN_ID,
    name="Executive Decision Briefing",
    capability_type="use_case",
    description="Governed executive briefing workflow with decision memory and traceability.",
    business_owner="CEO Office",
    policy_owner="Corporate Governance",
    priority="high",
    status="active",
)
agent = Agent(
    agent_id=AGENT_ID,
    capability_id=CAPABILITY_ID,
    name="Executive Briefing Agent",
    role="decision_interpreter",
    description="Composes core skills to produce governed executive briefings.",
    allowed_autonomy_levels=["L0", "L1"],
    status="active",
)


@app.get("/", response_class=HTMLResponse)
def demo_home(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "platform": platform,
            "domain": domain,
            "capability": capability,
            "agent": agent,
            "skill_count": len(orchestrator.skills),
        },
    )


@app.get("/health")
def health() -> dict[str, object]:
    return {"status": "ok", "platform": platform.platform_id, "capability": capability.capability_id}


@app.get("/catalog/skills")
def catalog_skills() -> dict[str, object]:
    return {
        "platform": platform,
        "domain": domain,
        "capability": capability,
        "agent": agent,
        "skills": [skill.metadata for skill in orchestrator.skills],
    }


@app.post("/runs/executive-briefing", response_model=ExecutiveBriefingResponse)
def run_executive_briefing(request: ExecutiveBriefingRequest) -> ExecutiveBriefingResponse:
    if request.requested_provider != "mock":
        raise HTTPException(
            status_code=400,
            detail="This PoC is wired for mock execution by default. Use provider=mock until a live gateway is implemented.",
        )
    return orchestrator.run(request)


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
