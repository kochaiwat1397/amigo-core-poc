# Write Decision Rationale

Transforms upstream model outputs into the final structured rationale payload for response and memory writing.

## Contract

- Script entrypoint: `scripts/handler.py`
- Export: `build_skill_definition(model_gateway)`
- Output keys:
  - `interpretation`
  - `recommended_action`
  - `why_this_matters`
  - `risks`
  - `assumptions`
  - `confidence`
  - `escalation_note`

