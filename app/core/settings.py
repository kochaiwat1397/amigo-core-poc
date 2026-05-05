from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"
FIXTURES_DIR = DATA_DIR / "fixtures"
RUNS_DIR = DATA_DIR / "runs"
MEMORY_DIR = DATA_DIR / "memory"

PLATFORM_ID = "amigo-core-v2"
DOMAIN_ID = "strategy"
CAPABILITY_ID = "executive-decision-briefing"
AGENT_ID = "executive-briefing-agent"

ALLOWED_ROLES = {
    "ceo",
    "coo",
    "cfo",
    "bu_head",
    "strategy_lead",
    "executive_analyst",
}

POC_ALLOWED_AUTONOMY_LEVELS = {"L0", "L1"}
POC_ALLOWED_PROVIDERS = {"mock", "openai"}

