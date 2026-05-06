from __future__ import annotations

from dataclasses import dataclass

from app.core.budget import BudgetService
from app.core.contracts import Platform
from app.core.decision_memory import DecisionMemoryService
from app.core.governance.autonomy import AutonomyService
from app.core.governance.policy import PolicyService
from app.core.model_gateway import MockModelGateway, ModelGateway
from app.core.registry.plugins import load_use_case_plugins
from app.core.registry.use_cases import UseCaseManifest
from app.core.settings import PLATFORM_ID
from app.core.trace import TraceService


@dataclass
class RuntimeServices:
    autonomy_service: AutonomyService
    policy_service: PolicyService
    budget_service: BudgetService
    trace_service: TraceService
    decision_memory_service: DecisionMemoryService
    model_gateway: ModelGateway


@dataclass
class AppRuntime:
    platform: Platform
    services: RuntimeServices
    use_cases: dict[str, UseCaseManifest]

    @property
    def default_use_case(self) -> UseCaseManifest:
        return next(iter(self.use_cases.values()))


def build_model_gateway(provider: str = "mock") -> ModelGateway:
    if provider == "mock":
        return MockModelGateway()
    raise ValueError(f"Unsupported provider bootstrap request: {provider}")


def build_runtime(provider: str = "mock") -> AppRuntime:
    services = RuntimeServices(
        autonomy_service=AutonomyService(),
        policy_service=PolicyService(),
        budget_service=BudgetService(),
        trace_service=TraceService(),
        decision_memory_service=DecisionMemoryService(),
        model_gateway=build_model_gateway(provider),
    )
    platform = Platform(
        platform_id=PLATFORM_ID,
        name="AmIgo Core",
        version="0.1.0",
        description="Enterprise intelligence kernel proof of concept.",
        status="active",
    )
    runtime = AppRuntime(platform=platform, services=services, use_cases={})
    manifests = [plugin.build_manifest(runtime) for plugin in load_use_case_plugins()]
    runtime.use_cases = {manifest.use_case_id: manifest for manifest in manifests}
    return runtime
