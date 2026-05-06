from __future__ import annotations

from app.core.contracts import Skill
from app.core.registry.skills import SkillContext, SkillDefinition, SkillExecutionResult


def build_skill_definition(model_gateway) -> SkillDefinition:
    def handler(context: SkillContext) -> SkillExecutionResult:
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

    return SkillDefinition(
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
        handler=handler,
    )

