from __future__ import annotations

from app.core.contracts import Skill
from app.core.registry.skills import SkillContext, SkillDefinition, SkillExecutionResult


def build_skill_definition(model_gateway) -> SkillDefinition:
    def handler(context: SkillContext) -> SkillExecutionResult:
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

    return SkillDefinition(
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
        handler=handler,
    )

