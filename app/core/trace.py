from __future__ import annotations

from datetime import UTC, datetime

from app.core.contracts import (
    ExecutionRun,
    ExecutionTraceRecord,
    ExecutionTraceView,
    GovernanceDecision,
    KnowledgeAccess,
    Output,
    SkillInvocation,
    ToolInvocation,
)
from app.core.settings import RUNS_DIR
from app.storage.json_store import JsonStore


class TraceService:
    def __init__(self) -> None:
        self.store = JsonStore(RUNS_DIR)

    def create_trace(self, run: ExecutionRun) -> ExecutionTraceRecord:
        trace = ExecutionTraceRecord(execution_run=run)
        self.persist(trace)
        return trace

    def add_skill_invocation(self, trace: ExecutionTraceRecord, invocation: SkillInvocation) -> None:
        trace.skill_invocations.append(invocation)
        self.persist(trace)

    def add_tool_invocation(self, trace: ExecutionTraceRecord, invocation: ToolInvocation) -> None:
        trace.tool_invocations.append(invocation)
        self.persist(trace)

    def add_knowledge_access(self, trace: ExecutionTraceRecord, access: KnowledgeAccess) -> None:
        trace.knowledge_accesses.append(access)
        self.persist(trace)

    def finalize_skill_invocation(self, invocation: SkillInvocation, *, status: str, token_count: int, cost_usd: float, latency_ms: int) -> None:
        invocation.status = status
        invocation.token_count = token_count
        invocation.cost_usd = cost_usd
        invocation.latency_ms = latency_ms
        invocation.ended_at = datetime.now(UTC)

    def finalize_tool_invocation(self, invocation: ToolInvocation, *, status: str, cost_usd: float, latency_ms: int) -> None:
        invocation.status = status
        invocation.cost_usd = cost_usd
        invocation.latency_ms = latency_ms
        invocation.ended_at = datetime.now(UTC)

    def attach_governance(self, trace: ExecutionTraceRecord, decision: GovernanceDecision) -> None:
        trace.governance_decision = decision
        self.persist(trace)

    def attach_output(self, trace: ExecutionTraceRecord, output: Output) -> None:
        trace.output = output
        self.persist(trace)

    def persist(self, trace: ExecutionTraceRecord) -> None:
        self.store.save_json(f"{trace.execution_run.execution_run_id}.json", trace.model_dump(mode="json"))

    def mark_run(self, trace: ExecutionTraceRecord, *, status: str) -> None:
        trace.execution_run.status = status
        if status in {"completed", "blocked", "failed"}:
            trace.execution_run.ended_at = datetime.now(UTC)
        self.persist(trace)

    def load(self, execution_run_id: str) -> ExecutionTraceRecord:
        payload = self.store.load_json(f"{execution_run_id}.json")
        return ExecutionTraceRecord.model_validate(payload)

    def view(self, execution_run_id: str) -> ExecutionTraceView:
        trace = self.load(execution_run_id)
        return ExecutionTraceView(
            execution_run_id=trace.execution_run.execution_run_id,
            status=trace.execution_run.status,
            requested_autonomy_level=trace.execution_run.requested_autonomy_level,
            granted_autonomy_level=trace.execution_run.granted_autonomy_level,
            total_tokens=trace.execution_run.total_tokens,
            total_cost_usd=trace.execution_run.total_cost_usd,
            total_latency_ms=trace.execution_run.total_latency_ms,
            skill_invocations=trace.skill_invocations,
            tool_invocations=trace.tool_invocations,
            knowledge_accesses=trace.knowledge_accesses,
            governance_decision=trace.governance_decision,
            output_summary=trace.output.summary if trace.output else None,
        )

