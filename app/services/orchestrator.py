from __future__ import annotations

from fastapi import HTTPException

from app.core.settings import AGENT_ID, CAPABILITY_ID, DOMAIN_ID, FIXTURES_DIR, PLATFORM_ID
from app.models.schemas import (
    DecisionMemoryRecord,
    DecisionRecommendation,
    EvidenceItem,
    ExecutiveBriefingRequest,
    ExecutiveBriefingResponse,
    ExecutionRun,
    GovernanceDecision,
    KnowledgeAccess,
    Output,
    SkillInvocation,
    ToolInvocation,
)
from app.services.autonomy import AutonomyService
from app.services.budget import BudgetService
from app.services.decision_memory import DecisionMemoryService
from app.services.policy import PolicyService
from app.services.trace import TraceService
from app.skills.registry import SkillContext, SkillDefinition
from app.storage.json_store import JsonStore


class ExecutiveBriefingOrchestrator:
    def __init__(
        self,
        *,
        autonomy_service: AutonomyService,
        policy_service: PolicyService,
        budget_service: BudgetService,
        trace_service: TraceService,
        decision_memory_service: DecisionMemoryService,
        skills: list[SkillDefinition],
    ) -> None:
        self.autonomy_service = autonomy_service
        self.policy_service = policy_service
        self.budget_service = budget_service
        self.trace_service = trace_service
        self.decision_memory_service = decision_memory_service
        self.skills = skills
        self.skill_map = {skill.metadata.skill_id: skill for skill in skills}
        self.fixture_store = JsonStore(FIXTURES_DIR)

    def run(self, request: ExecutiveBriefingRequest) -> ExecutiveBriefingResponse:
        execution_run = ExecutionRun(
            platform_id=PLATFORM_ID,
            domain_id=DOMAIN_ID,
            capability_id=CAPABILITY_ID,
            status="running",
            requested_autonomy_level=request.requested_autonomy_level,
        )
        trace = self.trace_service.create_trace(execution_run)

        governance = self._govern(request)
        trace.execution_run.granted_autonomy_level = governance.granted_autonomy_level
        self.trace_service.attach_governance(trace, governance)

        if not governance.allowed:
            self.trace_service.mark_run(trace, status="blocked")
            raise HTTPException(status_code=403, detail=governance.model_dump(mode="json"))

        fixture_payload = self.fixture_store.load_json("executive_briefing_case.json")
        requested_skill_ids = request.requested_skill_ids or [skill.metadata.skill_id for skill in self.skills]

        state: dict[str, object] = {}
        evidence: list[EvidenceItem] = []

        for skill_id in requested_skill_ids:
            skill = self.skill_map[skill_id]
            invocation = SkillInvocation(
                execution_run_id=execution_run.execution_run_id,
                agent_id=AGENT_ID,
                skill_id=skill_id,
                status="running",
            )
            self.trace_service.add_skill_invocation(trace, invocation)

            result = skill.handler(
                SkillContext(
                    provider=request.requested_provider,
                    case_summary=request.case_summary,
                    fixture_payload=fixture_payload,
                    state=state,
                )
            )
            state[skill_id] = result.data

            tool_invocation = ToolInvocation(
                skill_invocation_id=invocation.skill_invocation_id,
                tool_interface_id=result.tool_interface_id,
                status="running",
            )
            self.trace_service.add_tool_invocation(trace, tool_invocation)

            self.trace_service.finalize_skill_invocation(
                invocation,
                status="completed",
                token_count=result.token_count,
                cost_usd=result.cost_usd,
                latency_ms=result.latency_ms,
            )
            self.trace_service.finalize_tool_invocation(
                tool_invocation,
                status="completed",
                cost_usd=result.cost_usd,
                latency_ms=result.latency_ms,
            )

            self.budget_service.record(execution_run, result.token_count, result.cost_usd, result.latency_ms)

            for source in result.knowledge_sources:
                self.trace_service.add_knowledge_access(
                    trace,
                    KnowledgeAccess(
                        tool_invocation_id=tool_invocation.tool_invocation_id,
                        knowledge_source_id=str(source["knowledge_source_id"]),
                        access_type="read",
                        relevance_score=float(source["relevance_score"]),
                    ),
                )

            if "evidence" in result.data:
                evidence.extend(EvidenceItem.model_validate(item) for item in result.data["evidence"])

            self.trace_service.persist(trace)

        if not self.budget_service.within_limits(execution_run):
            self.trace_service.mark_run(trace, status="blocked")
            raise HTTPException(status_code=429, detail="Run exceeded PoC runtime budget limits.")

        rationale = state["write_decision_rationale"]
        recommendation = DecisionRecommendation(
            recommendation=rationale["recommended_action"],
            why_this_matters=rationale["why_this_matters"],
            interpretation=rationale["interpretation"],
            assumptions=rationale["assumptions"],
            risks=rationale["risks"],
            escalation_note=rationale["escalation_note"],
            confidence=rationale["confidence"],
        )

        output = Output(
            execution_run_id=execution_run.execution_run_id,
            capability_id=CAPABILITY_ID,
            agent_id=AGENT_ID,
            output_type="executive_decision_brief",
            summary=recommendation.recommendation,
            status="completed",
        )
        self.trace_service.attach_output(trace, output)
        self.trace_service.mark_run(trace, status="completed")

        memory = self.decision_memory_service.save(
            DecisionMemoryRecord(
                execution_run_id=execution_run.execution_run_id,
                capability_id=CAPABILITY_ID,
                case_summary=request.case_summary,
                input_context={
                    "role": request.role,
                    "requested_provider": request.requested_provider,
                    "requested_autonomy_level": request.requested_autonomy_level,
                    "additional_context": request.additional_context,
                },
                evidence=evidence,
                interpretation=recommendation.interpretation,
                assumptions=recommendation.assumptions,
                risks=recommendation.risks,
                recommended_action=recommendation.recommendation,
            )
        )

        return ExecutiveBriefingResponse(
            execution_run_id=execution_run.execution_run_id,
            autonomy_decision=governance,
            policy_results=governance.policy_results,
            evidence=evidence,
            interpretation=recommendation.interpretation,
            assumptions=recommendation.assumptions,
            risks=recommendation.risks,
            recommended_action=recommendation.recommendation,
            why_this_matters=recommendation.why_this_matters,
            escalation_note=recommendation.escalation_note,
            trace_reference=f"/runs/{execution_run.execution_run_id}",
            decision_memory_id=memory.decision_id,
        )

    def _govern(self, request: ExecutiveBriefingRequest) -> GovernanceDecision:
        autonomy = self.autonomy_service.evaluate(request.requested_autonomy_level)
        requested_skill_ids = request.requested_skill_ids or [skill.metadata.skill_id for skill in self.skills]
        policy_results = self.policy_service.evaluate(
            role=request.role,
            provider=request.requested_provider,
            requested_skill_ids=requested_skill_ids,
            skill_catalog=[skill.metadata for skill in self.skills],
        )
        autonomy.policy_results = policy_results
        if not all(result.passed for result in policy_results):
            autonomy.allowed = False
            autonomy.escalation_required = True
            autonomy.reasons.append("One or more policy checks failed.")
        return autonomy

