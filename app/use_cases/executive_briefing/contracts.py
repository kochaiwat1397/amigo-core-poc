from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from app.core.contracts import AutonomyLevel, EvidenceItem, GovernanceDecision, PolicyCheckResult


class ExecutiveBriefingRequest(BaseModel):
    role: str
    requested_autonomy_level: AutonomyLevel
    case_summary: str
    case_id: str = "executive-briefing-q3-capex"
    requested_provider: str = "mock"
    requested_skill_ids: list[str] | None = None
    additional_context: dict[str, Any] = Field(default_factory=dict)


class ExecutiveBriefingResponse(BaseModel):
    execution_run_id: str
    autonomy_decision: GovernanceDecision
    policy_results: list[PolicyCheckResult]
    evidence: list[EvidenceItem]
    interpretation: str
    assumptions: list[str]
    risks: list[str]
    recommended_action: str
    why_this_matters: str
    escalation_note: str | None
    trace_reference: str
    decision_memory_id: str
