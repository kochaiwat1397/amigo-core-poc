from __future__ import annotations

from fastapi import APIRouter

from app.core.contracts import Agent, Capability, Domain
from app.core.orchestration.engine import UseCaseExecutionSpec, UseCaseOrchestrator
from app.core.registry.use_cases import UseCaseManifest
from app.core.settings import ROOT_DIR
from app.use_cases.executive_presentation.api.router import build_router
from app.use_cases.executive_presentation.contracts import ExecutivePresentationResponse
from app.use_cases.executive_presentation.skills import build_skill_registry

USE_CASE_ROOT = ROOT_DIR / "app" / "use_cases" / "executive_presentation"


def build_manifest(runtime) -> UseCaseManifest:
    domain = Domain(
        domain_id="strategy",
        platform_id=runtime.platform.platform_id,
        name="Strategy",
        description="Executive narrative and portfolio decision support.",
        owner_role="strategy_lead",
        status="active",
    )
    capability = Capability(
        capability_id="executive-presentation-intelligence",
        domain_id=domain.domain_id,
        name="Executive Presentation Intelligence",
        capability_type="use_case",
        description="Governed presentation workflow with claim spine, proof-object selection, and artifact packaging.",
        business_owner="Strategy / Corporate Planning",
        policy_owner="AmIgo Governance Office",
        priority="high",
        status="active",
    )
    agent = Agent(
        agent_id="executive-presentation-orchestrator",
        capability_id=capability.capability_id,
        name="Executive Presentation Orchestrator",
        role="governed_presentation_assembly",
        description="Composes reusable presentation skills into an executive-ready draft deck package.",
        allowed_autonomy_levels=["L0", "L1"],
        status="active",
    )
    skills = build_skill_registry(runtime.services.model_gateway)

    def response_factory(state, evidence, governance, execution_run_id: str, decision_memory_id: str) -> ExecutivePresentationResponse:
        rationale = state["write_decision_rationale"]
        return ExecutivePresentationResponse(
            execution_run_id=execution_run_id,
            autonomy_decision=governance,
            policy_results=governance.policy_results,
            evidence=evidence,
            claim_spine=state["structure_claim_spine"],
            presentation_package=state["assemble_presentation_package"],
            interpretation=rationale["interpretation"],
            assumptions=rationale["assumptions"],
            risks=rationale["risks"],
            recommended_action=rationale["recommended_action"],
            why_this_matters=rationale["why_this_matters"],
            escalation_note=rationale["escalation_note"],
            trace_reference=f"/runs/{execution_run_id}",
            decision_memory_id=decision_memory_id,
        )

    orchestrator = UseCaseOrchestrator(
        autonomy_service=runtime.services.autonomy_service,
        policy_service=runtime.services.policy_service,
        budget_service=runtime.services.budget_service,
        trace_service=runtime.services.trace_service,
        decision_memory_service=runtime.services.decision_memory_service,
        spec=UseCaseExecutionSpec(
            platform=runtime.platform,
            domain_id=domain.domain_id,
            capability=capability,
            agent=agent,
            skills=skills,
            fixture_root=USE_CASE_ROOT / "fixtures",
            fixture_name="executive_presentation_case.json",
            response_factory=response_factory,
        ),
    )

    manifest = UseCaseManifest(
        plugin_id="executive_presentation",
        plugin_version="0.1.0",
        use_case_id="executive_presentation",
        platform=runtime.platform,
        domain=domain,
        capability=capability,
        agent=agent,
        router=APIRouter(),
        skills=skills,
        fixture_root=USE_CASE_ROOT / "fixtures",
        template_root=USE_CASE_ROOT / "ui" / "templates",
        static_root=USE_CASE_ROOT / "ui" / "static",
    )
    manifest.router = build_router(manifest=manifest, orchestrator=orchestrator)
    return manifest
