from __future__ import annotations

from app.core.contracts import EvidenceItem, Skill
from app.core.model_gateway import ModelGateway
from app.core.registry.skills import SkillContext, SkillDefinition, SkillExecutionResult


def _fixture_source(source_id: str, summary: str, citation: str, relevance_score: float) -> dict[str, object]:
    return {
        "knowledge_source_id": source_id,
        "name": source_id,
        "source_type": "fixture_json",
        "system": "local_fixture_store",
        "location_ref": citation,
        "sensitivity_level": "internal",
        "description": summary,
        "status": "active",
        "relevance_score": relevance_score,
    }


def build_skill_registry(model_gateway: ModelGateway) -> list[SkillDefinition]:
    def retrieve_kpi_context(context: SkillContext) -> SkillExecutionResult:
        kpi = context.fixture_payload["kpi_context"]
        evidence = [
            EvidenceItem(
                evidence_id="evidence-kpi-1",
                source_name="q3_finance_dashboard",
                source_type="warehouse_view",
                summary=f"Revenue growth: {kpi['revenue_growth']}; margin forecast: {kpi['margin_forecast']}.",
                citation="app/use_cases/executive_briefing/fixtures/executive_briefing_case.json#/kpi_context",
                relevance_score=0.94,
            ),
            EvidenceItem(
                evidence_id="evidence-kpi-2",
                source_name="supply_risk_dashboard",
                source_type="warehouse_view",
                summary=f"Supplier concentration: {kpi['supplier_concentration']}; capex overrun risk: {kpi['capex_overrun_risk']}.",
                citation="app/use_cases/executive_briefing/fixtures/executive_briefing_case.json#/kpi_context",
                relevance_score=0.89,
            ),
        ]
        return SkillExecutionResult(
            data={"kpi_context": kpi, "evidence": [item.model_dump() for item in evidence]},
            tool_interface_id="tool-fixture-retrieval",
            tool_name="Fixture Retrieval Adapter",
            tool_provider="local",
            knowledge_sources=[
                _fixture_source("executive_briefing.kpi_context", "KPI and trend context fixture.", evidence[0].citation, 0.94)
            ],
            latency_ms=8,
        )

    def retrieve_policy_context(context: SkillContext) -> SkillExecutionResult:
        policy = context.fixture_payload["policy_context"]
        evidence = [
            EvidenceItem(
                evidence_id="evidence-policy-1",
                source_name="capital_governance_policy",
                source_type="document_repository",
                summary=policy["board_threshold_rule"],
                citation="app/use_cases/executive_briefing/fixtures/executive_briefing_case.json#/policy_context",
                relevance_score=0.92,
            )
        ]
        return SkillExecutionResult(
            data={"policy_context": policy, "evidence": [item.model_dump() for item in evidence]},
            tool_interface_id="tool-policy-fixture",
            tool_name="Policy Fixture Adapter",
            tool_provider="local",
            knowledge_sources=[
                _fixture_source("executive_briefing.policy_context", "Policy and control context fixture.", evidence[0].citation, 0.92)
            ],
            latency_ms=6,
        )

    def retrieve_prior_precedents(context: SkillContext) -> SkillExecutionResult:
        precedents = context.fixture_payload["prior_precedents"]
        evidence = [
            EvidenceItem(
                evidence_id=f"evidence-precedent-{index + 1}",
                source_name=precedent["case_name"],
                source_type="institutional_memory",
                summary=precedent["summary"],
                citation="app/use_cases/executive_briefing/fixtures/executive_briefing_case.json#/prior_precedents",
                relevance_score=0.86 - (index * 0.05),
            )
            for index, precedent in enumerate(precedents)
        ]
        return SkillExecutionResult(
            data={"prior_precedents": precedents, "evidence": [item.model_dump() for item in evidence]},
            tool_interface_id="tool-memory-fixture",
            tool_name="Institutional Memory Fixture Adapter",
            tool_provider="local",
            knowledge_sources=[
                _fixture_source("executive_briefing.prior_precedents", "Historical precedent fixture.", evidence[0].citation, 0.86)
            ],
            latency_ms=7,
        )

    def summarize_evidence(context: SkillContext) -> SkillExecutionResult:
        payload = {
            "case_summary": context.case_summary,
            "kpi_context": context.state["retrieve_kpi_context"]["kpi_context"],
            "policy_context": context.state["retrieve_policy_context"]["policy_context"],
            "prior_precedents": context.state["retrieve_prior_precedents"]["prior_precedents"],
        }
        result = model_gateway.generate("summarize_evidence", payload)
        return SkillExecutionResult(
            data=result.content,
            tool_interface_id=f"tool-model-{model_gateway.provider_name}",
            tool_name="Model Gateway",
            tool_provider=model_gateway.provider_name,
            knowledge_sources=[],
            token_count=result.token_count,
            cost_usd=result.cost_usd,
            latency_ms=result.latency_ms,
        )

    def compare_options(context: SkillContext) -> SkillExecutionResult:
        payload = {
            "options": context.fixture_payload["decision_options"],
            "summary": context.state["summarize_evidence"],
        }
        result = model_gateway.generate("compare_options", payload)
        return SkillExecutionResult(
            data=result.content,
            tool_interface_id=f"tool-model-{model_gateway.provider_name}",
            tool_name="Model Gateway",
            tool_provider=model_gateway.provider_name,
            knowledge_sources=[],
            token_count=result.token_count,
            cost_usd=result.cost_usd,
            latency_ms=result.latency_ms,
        )

    def generate_decision_brief(context: SkillContext) -> SkillExecutionResult:
        payload = {
            "summary": context.state["summarize_evidence"],
            "options": context.state["compare_options"],
            "organizational_context": context.fixture_payload["organizational_context"],
        }
        result = model_gateway.generate("generate_decision_brief", payload)
        return SkillExecutionResult(
            data=result.content,
            tool_interface_id=f"tool-model-{model_gateway.provider_name}",
            tool_name="Model Gateway",
            tool_provider=model_gateway.provider_name,
            knowledge_sources=[],
            token_count=result.token_count,
            cost_usd=result.cost_usd,
            latency_ms=result.latency_ms,
        )

    def write_decision_rationale(context: SkillContext) -> SkillExecutionResult:
        summary = context.state["summarize_evidence"]
        option = context.state["compare_options"]
        brief = context.state["generate_decision_brief"]
        return SkillExecutionResult(
            data={
                "interpretation": brief["interpretation"],
                "recommended_action": brief["recommendation"],
                "why_this_matters": brief["why_this_matters"],
                "risks": summary["risk_signals"],
                "assumptions": summary["assumptions"],
                "confidence": option["confidence"],
                "escalation_note": brief["escalation_note"],
            },
            tool_interface_id="tool-rationale-composer",
            tool_name="Decision Rationale Composer",
            tool_provider="internal",
            knowledge_sources=[],
            latency_ms=4,
        )

    return [
        SkillDefinition(
            metadata=Skill(
                skill_id="retrieve_kpi_context",
                name="Retrieve KPI Context",
                version="0.1.0",
                skill_class="Context Skills",
                description="Loads KPI and trend context for the executive briefing case.",
                domain_pack="executive_briefing",
                allowed_autonomy_levels=["L0", "L1"],
                allowed_providers=["mock", "openai"],
                status="active",
            ),
            handler=retrieve_kpi_context,
        ),
        SkillDefinition(
            metadata=Skill(
                skill_id="retrieve_policy_context",
                name="Retrieve Policy Context",
                version="0.1.0",
                skill_class="Context Skills",
                description="Loads policy and control context for the executive briefing case.",
                domain_pack="executive_briefing",
                allowed_autonomy_levels=["L0", "L1"],
                allowed_providers=["mock", "openai"],
                status="active",
            ),
            handler=retrieve_policy_context,
        ),
        SkillDefinition(
            metadata=Skill(
                skill_id="retrieve_prior_precedents",
                name="Retrieve Prior Precedents",
                version="0.1.0",
                skill_class="Context Skills",
                description="Loads prior precedent context from institutional memory fixtures.",
                domain_pack="executive_briefing",
                allowed_autonomy_levels=["L0", "L1"],
                allowed_providers=["mock", "openai"],
                status="active",
            ),
            handler=retrieve_prior_precedents,
        ),
        SkillDefinition(
            metadata=Skill(
                skill_id="summarize_evidence",
                name="Summarize Evidence",
                version="0.1.0",
                skill_class="Analysis Skills",
                description="Synthesizes evidence into risks and assumptions.",
                domain_pack="executive_briefing",
                allowed_autonomy_levels=["L0", "L1"],
                allowed_providers=["mock", "openai"],
                status="active",
            ),
            handler=summarize_evidence,
        ),
        SkillDefinition(
            metadata=Skill(
                skill_id="compare_options",
                name="Compare Options",
                version="0.1.0",
                skill_class="Analysis Skills",
                description="Compares action paths and selects a preferred option.",
                domain_pack="executive_briefing",
                allowed_autonomy_levels=["L0", "L1"],
                allowed_providers=["mock", "openai"],
                status="active",
            ),
            handler=compare_options,
        ),
        SkillDefinition(
            metadata=Skill(
                skill_id="generate_decision_brief",
                name="Generate Decision Brief",
                version="0.1.0",
                skill_class="Decision Skills",
                description="Produces the executive recommendation and business framing.",
                domain_pack="executive_briefing",
                allowed_autonomy_levels=["L0", "L1"],
                allowed_providers=["mock", "openai"],
                status="active",
            ),
            handler=generate_decision_brief,
        ),
        SkillDefinition(
            metadata=Skill(
                skill_id="write_decision_rationale",
                name="Write Decision Rationale",
                version="0.1.0",
                skill_class="Traceability Skills",
                description="Formats the rationale payload for response and decision memory.",
                domain_pack="executive_briefing",
                allowed_autonomy_levels=["L0", "L1"],
                allowed_providers=["mock", "openai"],
                status="active",
            ),
            handler=write_decision_rationale,
        ),
    ]

