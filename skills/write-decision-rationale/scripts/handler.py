from __future__ import annotations

from app.core.contracts import Skill
from app.core.registry.skills import SkillContext, SkillDefinition, SkillExecutionResult


def build_skill_definition(_model_gateway) -> SkillDefinition:
    def handler(context: SkillContext) -> SkillExecutionResult:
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

    return SkillDefinition(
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
        handler=handler,
    )

