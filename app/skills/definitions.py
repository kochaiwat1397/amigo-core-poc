"""Compatibility exports for skill-registry builders.

The runtime now loads skills from use-case-specific modules under
``app.use_cases.*.skills``.
"""

from app.use_cases.executive_briefing.skills import build_skill_registry  # noqa: F401
from app.use_cases.executive_presentation.skills import build_skill_registry as build_presentation_skill_registry  # noqa: F401
