from __future__ import annotations

from app.core.contracts import Skill
from app.core.registry.skills import SkillContext, SkillDefinition, SkillExecutionResult


def build_skill_definition(model_gateway) -> SkillDefinition:
    def handler(context: SkillContext) -> SkillExecutionResult:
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

    return SkillDefinition(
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
        handler=handler,
    )

