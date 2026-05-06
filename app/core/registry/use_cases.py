from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from fastapi import APIRouter

from app.core.contracts import Agent, Capability, Domain, Platform
from app.core.registry.skills import SkillDefinition


@dataclass
class UseCaseManifest:
    plugin_id: str
    plugin_version: str
    use_case_id: str
    platform: Platform
    domain: Domain
    capability: Capability
    agent: Agent
    router: APIRouter
    skills: list[SkillDefinition]
    fixture_root: Path
    template_root: Path
    static_root: Path
