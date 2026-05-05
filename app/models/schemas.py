from __future__ import annotations

from datetime import UTC, datetime
from typing import Any, Literal
from uuid import uuid4

from pydantic import BaseModel, Field


AutonomyLevel = Literal["L0", "L1", "L2", "L3", "L4"]
CapabilityType = Literal["core", "use_case"]
SkillClass = Literal["Context Skills", "Analysis Skills", "Decision Skills", "Governance Skills", "Traceability Skills", "Domain Skills"]
ExecutionStatus = Literal["pending", "running", "completed", "blocked", "failed"]


class Platform(BaseModel):
    platform_id: str
    name: str
    version: str
    description: str
    status: str


class Domain(BaseModel):
    domain_id: str
    platform_id: str
    name: str
    description: str
    owner_role: str
    status: str


class Capability(BaseModel):
    capability_id: str
    domain_id: str
    name: str
    capability_type: CapabilityType
    description: str
    business_owner: str
    policy_owner: str
    priority: str
    status: str


class Agent(BaseModel):
    agent_id: str
    capability_id: str
    name: str
    role: str
    description: str
    allowed_autonomy_levels: list[AutonomyLevel]
    status: str


class Skill(BaseModel):
    skill_id: str
    name: str
    version: str
    skill_class: SkillClass
    description: str
    domain_pack: str
    allowed_autonomy_levels: list[AutonomyLevel]
    allowed_providers: list[str]
    status: str


class ToolInterface(BaseModel):
    tool_interface_id: str
    name: str
    interface_type: str
    provider: str
    description: str
    status: str


class KnowledgeSource(BaseModel):
    knowledge_source_id: str
    name: str
    source_type: str
    system: str
    location_ref: str
    sensitivity_level: str
    description: str
    status: str


class Output(BaseModel):
    output_id: str = Field(default_factory=lambda: f"output-{uuid4()}")
    execution_run_id: str
    capability_id: str
    agent_id: str
    output_type: str
    summary: str
    status: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class Approval(BaseModel):
    approval_id: str = Field(default_factory=lambda: f"approval-{uuid4()}")
    output_id: str
    approver_role: str
    decision: str
    comment: str
    approved_at: datetime | None = None
    status: str


class Outcome(BaseModel):
    outcome_id: str = Field(default_factory=lambda: f"outcome-{uuid4()}")
    capability_id: str
    output_id: str
    outcome_type: str
    summary: str
    measured_at: datetime | None = None
    status: str


class ExecutionRun(BaseModel):
    execution_run_id: str = Field(default_factory=lambda: f"run-{uuid4()}")
    platform_id: str
    domain_id: str
    capability_id: str
    status: ExecutionStatus
    requested_autonomy_level: AutonomyLevel
    granted_autonomy_level: AutonomyLevel | None = None
    started_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    ended_at: datetime | None = None
    total_tokens: int = 0
    total_cost_usd: float = 0.0
    total_latency_ms: int = 0


class SkillInvocation(BaseModel):
    skill_invocation_id: str = Field(default_factory=lambda: f"skill-{uuid4()}")
    execution_run_id: str
    agent_id: str
    skill_id: str
    status: ExecutionStatus
    started_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    ended_at: datetime | None = None
    token_count: int = 0
    cost_usd: float = 0.0
    latency_ms: int = 0


class ToolInvocation(BaseModel):
    tool_invocation_id: str = Field(default_factory=lambda: f"tool-{uuid4()}")
    skill_invocation_id: str
    tool_interface_id: str
    status: ExecutionStatus
    started_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    ended_at: datetime | None = None
    cost_usd: float = 0.0
    latency_ms: int = 0


class KnowledgeAccess(BaseModel):
    knowledge_access_id: str = Field(default_factory=lambda: f"knowledge-{uuid4()}")
    tool_invocation_id: str
    knowledge_source_id: str
    access_type: str
    relevance_score: float
    accessed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class EvidenceItem(BaseModel):
    evidence_id: str
    source_name: str
    source_type: str
    summary: str
    citation: str
    relevance_score: float


class PolicyCheckResult(BaseModel):
    policy_name: str
    passed: bool
    reason: str


class GovernanceDecision(BaseModel):
    allowed: bool
    requested_autonomy_level: AutonomyLevel
    granted_autonomy_level: AutonomyLevel | None = None
    escalation_required: bool = False
    reasons: list[str] = Field(default_factory=list)
    policy_results: list[PolicyCheckResult] = Field(default_factory=list)


class DecisionRecommendation(BaseModel):
    recommendation: str
    why_this_matters: str
    interpretation: str
    assumptions: list[str]
    risks: list[str]
    escalation_note: str | None = None
    confidence: float


class DecisionMemoryRecord(BaseModel):
    decision_id: str = Field(default_factory=lambda: f"decision-{uuid4()}")
    execution_run_id: str
    capability_id: str
    case_summary: str
    input_context: dict[str, Any]
    evidence: list[EvidenceItem]
    interpretation: str
    assumptions: list[str]
    risks: list[str]
    recommended_action: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class ExecutionTraceRecord(BaseModel):
    execution_run: ExecutionRun
    skill_invocations: list[SkillInvocation] = Field(default_factory=list)
    tool_invocations: list[ToolInvocation] = Field(default_factory=list)
    knowledge_accesses: list[KnowledgeAccess] = Field(default_factory=list)
    governance_decision: GovernanceDecision | None = None
    output: Output | None = None


class ExecutionTraceView(BaseModel):
    execution_run_id: str
    status: str
    requested_autonomy_level: AutonomyLevel
    granted_autonomy_level: AutonomyLevel | None
    total_tokens: int
    total_cost_usd: float
    total_latency_ms: int
    skill_invocations: list[SkillInvocation]
    tool_invocations: list[ToolInvocation]
    knowledge_accesses: list[KnowledgeAccess]
    governance_decision: GovernanceDecision | None
    output_summary: str | None = None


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
