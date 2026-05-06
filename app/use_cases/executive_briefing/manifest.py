from __future__ import annotations

from fastapi import APIRouter

from app.core.contracts import Agent, Capability, Domain
from app.core.orchestration.engine import UseCaseExecutionSpec, UseCaseOrchestrator
from app.core.registry.use_cases import UseCaseManifest
from app.core.settings import ROOT_DIR
from app.use_cases.executive_briefing.api.router import build_router
from app.use_cases.executive_briefing.contracts import ExecutiveBriefingResponse
from app.use_cases.executive_briefing.skills import build_skill_registry

USE_CASE_ROOT = ROOT_DIR / "app" / "use_cases" / "executive_briefing"


def build_manifest(runtime) -> UseCaseManifest:
    domain = Domain(
        domain_id="strategy",
        platform_id=runtime.platform.platform_id,
        name="Strategy",
        description="Cross-functional executive decision support.",
        owner_role="strategy_lead",
        status="active",
    )
    capability = Capability(
        capability_id="executive-decision-briefing",
        domain_id=domain.domain_id,
        name="Executive Decision Briefing",
        capability_type="use_case",
        description="Governed executive briefing workflow with decision memory and traceability.",
        business_owner="CEO Office",
        policy_owner="Corporate Governance",
        priority="high",
        status="active",
    )
    agent = Agent(
        agent_id="executive-briefing-agent",
        capability_id=capability.capability_id,
        name="Executive Briefing Agent",
        role="decision_interpreter",
        description="Composes core skills to produce governed executive briefings.",
        allowed_autonomy_levels=["L0", "L1"],
        status="active",
    )
    skills = build_skill_registry(runtime.services.model_gateway)

    def response_factory(state, evidence, governance, execution_run_id: str, decision_memory_id: str) -> ExecutiveBriefingResponse:
        rationale = state["write_decision_rationale"]
        return ExecutiveBriefingResponse(
            execution_run_id=execution_run_id,
            autonomy_decision=governance,
            policy_results=governance.policy_results,
            evidence=evidence,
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
            fixture_name="executive_briefing_case.json",
            response_factory=response_factory,
        ),
    )

    manifest = UseCaseManifest(
        plugin_id="executive_briefing",
        plugin_version="0.1.0",
        use_case_id="executive_briefing",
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
