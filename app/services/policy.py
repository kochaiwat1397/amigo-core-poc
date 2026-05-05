from __future__ import annotations

from app.core.settings import ALLOWED_ROLES, POC_ALLOWED_PROVIDERS
from app.models.schemas import PolicyCheckResult, Skill


class PolicyService:
    def evaluate(
        self,
        *,
        role: str,
        provider: str,
        requested_skill_ids: list[str],
        skill_catalog: list[Skill],
    ) -> list[PolicyCheckResult]:
        known_skill_ids = {skill.skill_id for skill in skill_catalog}
        unknown_skills = sorted(set(requested_skill_ids) - known_skill_ids)
        provider_allowed = provider in POC_ALLOWED_PROVIDERS
        skill_provider_violations = sorted(
            skill.skill_id for skill in skill_catalog if skill.skill_id in requested_skill_ids and provider not in skill.allowed_providers
        )

        return [
            PolicyCheckResult(
                policy_name="role_access",
                passed=role in ALLOWED_ROLES,
                reason=(
                    f"Role {role} is allowed to request executive briefings."
                    if role in ALLOWED_ROLES
                    else f"Role {role} is not permitted for this capability."
                ),
            ),
            PolicyCheckResult(
                policy_name="provider_eligibility",
                passed=provider_allowed,
                reason=(
                    f"Provider {provider} is allowed in the PoC."
                    if provider_allowed
                    else f"Provider {provider} is not allowed. Use one of: {', '.join(sorted(POC_ALLOWED_PROVIDERS))}."
                ),
            ),
            PolicyCheckResult(
                policy_name="skill_registration",
                passed=not unknown_skills,
                reason=(
                    "All requested skills are registered."
                    if not unknown_skills
                    else f"Unknown skills requested: {', '.join(unknown_skills)}."
                ),
            ),
            PolicyCheckResult(
                policy_name="skill_provider_eligibility",
                passed=not skill_provider_violations,
                reason=(
                    f"All requested skills allow provider {provider}."
                    if not skill_provider_violations
                    else (
                        f"Provider {provider} is not permitted for skills: "
                        f"{', '.join(skill_provider_violations)}."
                    )
                ),
            ),
        ]

