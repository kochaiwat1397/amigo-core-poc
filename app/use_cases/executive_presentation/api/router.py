from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.core.registry.use_cases import UseCaseManifest
from app.use_cases.executive_presentation.contracts import ExecutivePresentationRequest, ExecutivePresentationResponse


def build_router(
    *,
    manifest: UseCaseManifest,
    orchestrator,
) -> APIRouter:
    router = APIRouter()

    @router.get("/executive-presentation")
    def executive_presentation_home() -> dict[str, object]:
        return {
            "platform": manifest.platform,
            "domain": manifest.domain,
            "capability": manifest.capability,
            "agent": manifest.agent,
            "skill_count": len(manifest.skills),
            "run_endpoint": "/runs/executive-presentation",
        }

    @router.post("/runs/executive-presentation", response_model=ExecutivePresentationResponse)
    def run_executive_presentation(request: ExecutivePresentationRequest) -> ExecutivePresentationResponse:
        if request.requested_provider != "mock":
            raise HTTPException(
                status_code=400,
                detail="This PoC is wired for mock execution by default. Use provider=mock until a live gateway is implemented.",
            )
        return orchestrator.run(request)

    return router
