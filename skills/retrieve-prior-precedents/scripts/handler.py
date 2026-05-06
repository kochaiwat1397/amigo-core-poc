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

    return SkillDefinition(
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
        handler=handler,
    )

