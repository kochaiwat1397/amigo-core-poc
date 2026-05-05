from __future__ import annotations

from app.services.autonomy import AutonomyService
from app.services.budget import BudgetService
from app.services.decision_memory import DecisionMemoryService
from app.services.model_gateway import MockModelGateway, ModelGateway
from app.services.orchestrator import ExecutiveBriefingOrchestrator
from app.services.policy import PolicyService
from app.services.trace import TraceService
from app.skills.definitions import build_skill_registry


def build_model_gateway(provider: str = "mock") -> ModelGateway:
    if provider == "mock":
        return MockModelGateway()
    raise ValueError(f"Unsupported provider bootstrap request: {provider}")


def build_orchestrator(provider: str = "mock") -> ExecutiveBriefingOrchestrator:
    model_gateway = build_model_gateway(provider)
    return ExecutiveBriefingOrchestrator(
        autonomy_service=AutonomyService(),
        policy_service=PolicyService(),
        budget_service=BudgetService(),
        trace_service=TraceService(),
        decision_memory_service=DecisionMemoryService(),
        skills=build_skill_registry(model_gateway),
    )

