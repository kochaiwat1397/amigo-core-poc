from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"
RUNS_DIR = DATA_DIR / "runs"
MEMORY_DIR = DATA_DIR / "memory"

PLATFORM_ID = "amigo-core-v2"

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

LOCAL_USE_CASE_PLUGIN_MODULES = [
    "app.use_cases.executive_briefing",
    "app.use_cases.executive_presentation",
]

USE_CASE_PLUGIN_ENTRYPOINT_GROUP = "amigo.use_case_plugins"
