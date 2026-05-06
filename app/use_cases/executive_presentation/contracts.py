from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field

from app.core.contracts import AutonomyLevel, EvidenceItem, GovernanceDecision, PolicyCheckResult


class ClaimSlide(BaseModel):
    slide_number: int
    kicker: str
    claim_title: str
    proof_object: str
    support_note: str


class ClaimSpine(BaseModel):
    thesis: str
    audience: list[str]
    one_line_arc: str
    slides: list[ClaimSlide]


class PresentationPackage(BaseModel):
    deck_payload_ref: str
    contact_sheet_ref: str
    speaker_notes_ref: str
    preview_dir_ref: str
    review_summary: str


class ExecutivePresentationRequest(BaseModel):
    role: str
    requested_autonomy_level: AutonomyLevel
    case_summary: str
    case_id: str = "executive-presentation-transformation-review"
    decision_objective: str = "Align ExCom on the transformation portfolio narrative, risks, and next-quarter actions."
    audience: list[str] = Field(default_factory=lambda: ["CEO", "CFO", "BU Heads"])
    requested_provider: str = "mock"
    requested_skill_ids: list[str] | None = None
    additional_context: dict[str, Any] = Field(default_factory=dict)


class ExecutivePresentationResponse(BaseModel):
    execution_run_id: str
    autonomy_decision: GovernanceDecision
    policy_results: list[PolicyCheckResult]
    evidence: list[EvidenceItem]
    claim_spine: ClaimSpine
    presentation_package: PresentationPackage
    interpretation: str
    assumptions: list[str]
    risks: list[str]
    recommended_action: str
    why_this_matters: str
    escalation_note: str | None
    trace_reference: str
    decision_memory_id: str
