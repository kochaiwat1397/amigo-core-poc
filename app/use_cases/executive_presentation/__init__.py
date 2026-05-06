"""Executive presentation intelligence use case."""

from app.core.registry.plugins import UseCasePlugin
from app.use_cases.executive_presentation.manifest import build_manifest


def register() -> UseCasePlugin:
    return UseCasePlugin(
        plugin_id="executive_presentation",
        version="0.1.0",
        display_name="Executive Presentation Intelligence",
        build_manifest=build_manifest,
    )
