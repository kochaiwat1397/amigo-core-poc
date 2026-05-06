from __future__ import annotations

from app.core.contracts import DecisionMemoryRecord
from app.core.settings import MEMORY_DIR
from app.storage.json_store import JsonStore


class DecisionMemoryService:
    def __init__(self) -> None:
        self.store = JsonStore(MEMORY_DIR)

    def save(self, record: DecisionMemoryRecord) -> DecisionMemoryRecord:
        self.store.save_json(f"{record.decision_id}.json", record.model_dump(mode="json"))
        return record

    def list(self) -> list[DecisionMemoryRecord]:
        records: list[DecisionMemoryRecord] = []
        for path in self.store.list_json():
            records.append(DecisionMemoryRecord.model_validate(self.store.load_json(path.name)))
        return sorted(records, key=lambda item: item.created_at, reverse=True)

    def get(self, decision_id: str) -> DecisionMemoryRecord:
        payload = self.store.load_json(f"{decision_id}.json")
        return DecisionMemoryRecord.model_validate(payload)

