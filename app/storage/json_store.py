from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class JsonStore:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.root.mkdir(parents=True, exist_ok=True)

    def load_json(self, name: str) -> dict[str, Any]:
        path = self.root / name
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)

    def save_json(self, name: str, payload: dict[str, Any]) -> Path:
        path = self.root / name
        with path.open("w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, default=str)
        return path

    def list_json(self) -> list[Path]:
        return sorted(self.root.glob("*.json"))

