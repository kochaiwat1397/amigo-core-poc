from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.core.registry.use_cases import UseCaseManifest
from app.use_cases.executive_briefing.contracts import ExecutiveBriefingRequest, ExecutiveBriefingResponse


def build_router(
    *,
    manifest: UseCaseManifest,
    orchestrator,
) -> APIRouter:
    router = APIRouter()
    templates = Jinja2Templates(directory=str(manifest.template_root))

    @router.get("/", response_class=HTMLResponse)
    def demo_home(request: Request) -> HTMLResponse:
        return templates.TemplateResponse(
            request,
            "index.html",
            {
                "platform": manifest.platform,
                "domain": manifest.domain,
                "capability": manifest.capability,
                "agent": manifest.agent,
                "skill_count": len(manifest.skills),
            },
        )

    @router.post("/runs/executive-briefing", response_model=ExecutiveBriefingResponse)
    def run_executive_briefing(request: ExecutiveBriefingRequest) -> ExecutiveBriefingResponse:
        if request.requested_provider != "mock":
            raise HTTPException(
                status_code=400,
                detail="This PoC is wired for mock execution by default. Use provider=mock until a live gateway is implemented.",
            )
        return orchestrator.run(request)

    return router

