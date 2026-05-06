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

    return SkillDefinition(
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
        handler=handler,
    )

