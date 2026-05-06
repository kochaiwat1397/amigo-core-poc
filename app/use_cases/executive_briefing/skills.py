from __future__ import annotations

from pathlib import Path

from app.core.model_gateway import ModelGateway
from app.core.registry.skill_loader import load_skill_definition
from app.core.registry.skills import SkillDefinition
from app.core.settings import ROOT_DIR


def build_skill_registry(model_gateway: ModelGateway) -> list[SkillDefinition]:
    skill_roots = [
        ROOT_DIR / "skills" / "retrieve-kpi-context",
        ROOT_DIR / "skills" / "retrieve-policy-context",
        ROOT_DIR / "skills" / "retrieve-prior-precedents",
        ROOT_DIR / "skills" / "summarize-evidence",
        ROOT_DIR / "skills" / "compare-options",
        ROOT_DIR / "skills" / "generate-decision-brief",
        ROOT_DIR / "skills" / "write-decision-rationale",
    ]
    return [load_skill_definition(Path(skill_root), model_gateway) for skill_root in skill_roots]
