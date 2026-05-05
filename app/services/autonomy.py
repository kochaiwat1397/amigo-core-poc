from app.core.settings import POC_ALLOWED_AUTONOMY_LEVELS
from app.models.schemas import GovernanceDecision


class AutonomyService:
    def evaluate(self, requested_level: str) -> GovernanceDecision:
        if requested_level in POC_ALLOWED_AUTONOMY_LEVELS:
            return GovernanceDecision(
                allowed=True,
                requested_autonomy_level=requested_level,
                granted_autonomy_level=requested_level,
                escalation_required=False,
                reasons=[f"Autonomy level {requested_level} is permitted in the PoC."],
            )

        return GovernanceDecision(
            allowed=False,
            requested_autonomy_level=requested_level,
            granted_autonomy_level=None,
            escalation_required=True,
            reasons=[
                f"Autonomy level {requested_level} is outside the PoC guardrail.",
                "This PoC only allows L0-L1. Escalate to governance review for L2+ execution.",
            ],
        )

