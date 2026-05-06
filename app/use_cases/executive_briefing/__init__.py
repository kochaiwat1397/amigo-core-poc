"""Executive briefing use case package."""

from app.core.registry.plugins import UseCasePlugin
from app.use_cases.executive_briefing.manifest import build_manifest


def register() -> UseCasePlugin:
    return UseCasePlugin(
        plugin_id="executive_briefing",
        version="0.1.0",
        display_name="Executive Briefing",
        build_manifest=build_manifest,
    )
