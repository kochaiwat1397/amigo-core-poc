from __future__ import annotations

from app.core.contracts import EvidenceItem, Skill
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


def build_skill_definition(_model_gateway) -> SkillDefinition:
    def handler(context: SkillContext) -> SkillExecutionResult:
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

    return SkillDefinition(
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
        handler=handler,
    )

