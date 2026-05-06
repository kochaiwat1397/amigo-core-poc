from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


@dataclass
class ModelResult:
    content: dict[str, Any]
    token_count: int
    cost_usd: float
    latency_ms: int


class ModelGateway(ABC):
    provider_name: str

    @abstractmethod
    def generate(self, prompt_name: str, payload: dict[str, Any]) -> ModelResult:
        raise NotImplementedError


class MockModelGateway(ModelGateway):
    provider_name = "mock"

    def generate(self, prompt_name: str, payload: dict[str, Any]) -> ModelResult:
        if prompt_name == "summarize_evidence":
            content = {
                "summary": (
                    "Capital allocation pressure is rising because demand growth is slowing, procurement lead times remain volatile, "
                    "and the current capex plan exceeds the approved risk envelope."
                ),
                "risk_signals": [
                    "Supplier concentration remains above the board threshold.",
                    "Projected margin recovery depends on demand assumptions that are not yet validated.",
                ],
                "assumptions": [
                    "Q4 demand remains within the downside scenario range in the fixture.",
                    "No additional policy exception is granted for accelerated spend.",
                ],
            }
        elif prompt_name == "compare_options":
            content = {
                "preferred_option": "Approve a phased capex release with milestone gates.",
                "tradeoffs": "This protects liquidity and policy compliance while preserving priority projects with near-term payoff.",
                "confidence": 0.81,
            }
        elif prompt_name == "generate_decision_brief":
            content = {
                "recommendation": "Proceed with a phased release and require monthly checkpoint review by Finance and Strategy.",
                "why_this_matters": (
                    "This keeps the portfolio moving without locking the business into a full spend profile before demand visibility improves."
                ),
                "interpretation": (
                    "The strongest evidence supports a controlled approval path rather than a full stop or unconditional release."
                ),
                "escalation_note": "Escalate to CFO approval if downside demand indicators worsen for two consecutive periods.",
            }
        else:
            content = {}

        token_count = max(150, len(str(payload)) // 4)
        return ModelResult(content=content, token_count=token_count, cost_usd=0.0, latency_ms=25)


class OpenAIModelGateway(ModelGateway):
    provider_name = "openai"

    def generate(self, prompt_name: str, payload: dict[str, Any]) -> ModelResult:
        raise NotImplementedError("OpenAIModelGateway is intentionally a placeholder in this PoC.")

