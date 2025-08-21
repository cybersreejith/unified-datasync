from typing import Callable, Dict, Any, List
from pydantic import BaseModel

class SyncEvent(BaseModel):
    record: Dict[str, Any]

class DataSyncAgent:
    def __init__(self, mapper: Callable[[str, str, Dict[str, Any]], Dict[str, Any]]):
        self.mapper = mapper
        self.config: Dict[str, Any] = {"enabled": False, "source": None, "destinations": []}

    def configure(self, source: str, destinations: List[str], enabled: bool = True):
        self.config = {"enabled": enabled, "source": source, "destinations": destinations}

    def transform(self, source: str, dest: str, record: Dict[str, Any]) -> Dict[str, Any]:
        return self.mapper(source, dest, record)
