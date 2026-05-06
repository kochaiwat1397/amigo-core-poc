from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from app.core.contracts import Skill


@dataclass
class SkillContext:
    provider: str
    case_summary: str
    fixture_payload: dict[str, Any]
    state: dict[str, Any]


@dataclass
class SkillExecutionResult:
    data: dict[str, Any]
    tool_interface_id: str
    tool_name: str
    tool_provider: str
    knowledge_sources: list[dict[str, Any]]
    token_count: int = 0
    cost_usd: float = 0.0
    latency_ms: int = 0


SkillHandler = Callable[[SkillContext], SkillExecutionResult]


@dataclass
class SkillDefinition:
    metadata: Skill
    handler: SkillHandler

