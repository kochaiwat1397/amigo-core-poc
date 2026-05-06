from __future__ import annotations

import importlib.util
from pathlib import Path

from app.core.model_gateway import ModelGateway
from app.core.registry.skills import SkillDefinition


def load_skill_definition(skill_root: Path, model_gateway: ModelGateway) -> SkillDefinition:
    handler_path = skill_root / "scripts" / "handler.py"
    module_name = f"repo_skill_{skill_root.name.replace('-', '_')}"
    spec = importlib.util.spec_from_file_location(module_name, handler_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load skill handler from {handler_path}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    if not hasattr(module, "build_skill_definition"):
        raise AttributeError(f"{handler_path} must export build_skill_definition(model_gateway)")

    return module.build_skill_definition(model_gateway)
