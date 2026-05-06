"""Compatibility exports for pre-refactor imports.

Prefer importing shared contracts from ``app.core.contracts`` and
executive-briefing specific contracts from
``app.use_cases.executive_briefing.contracts``.
"""

from app.core.contracts import *  # noqa: F401,F403
from app.use_cases.executive_briefing.contracts import *  # noqa: F401,F403
from app.use_cases.executive_presentation.contracts import *  # noqa: F401,F403
