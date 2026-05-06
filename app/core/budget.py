from __future__ import annotations

from dataclasses import dataclass

from app.core.contracts import ExecutionRun


@dataclass
class BudgetSnapshot:
    token_count: int
    cost_usd: float
    latency_ms: int


class BudgetService:
    def __init__(self, max_tokens: int = 12000, max_cost_usd: float = 5.0, max_latency_ms: int = 15000) -> None:
        self.max_tokens = max_tokens
        self.max_cost_usd = max_cost_usd
        self.max_latency_ms = max_latency_ms

    def record(self, run: ExecutionRun, token_count: int, cost_usd: float, latency_ms: int) -> BudgetSnapshot:
        run.total_tokens += token_count
        run.total_cost_usd = round(run.total_cost_usd + cost_usd, 6)
        run.total_latency_ms += latency_ms
        return BudgetSnapshot(token_count=run.total_tokens, cost_usd=run.total_cost_usd, latency_ms=run.total_latency_ms)

    def within_limits(self, run: ExecutionRun) -> bool:
        return (
            run.total_tokens <= self.max_tokens
            and run.total_cost_usd <= self.max_cost_usd
            and run.total_latency_ms <= self.max_latency_ms
        )

