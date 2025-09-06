# Simple in-memory 'store' with JSON export/import.
import json
from typing import Any

class InMemoryRepo:
    def __init__(self):
        self.data: dict[str, Any] = {}

    def save(self, key: str, value: Any):
        self.data[key] = value

    def load(self, key: str, default=None):
        return self.data.get(key, default)

    def dump_json(self) -> str:
        return json.dumps(self.data, indent=2)
