from typing import Callable, Dict, Any

class MigratorAgent:
    def __init__(self, mapper: Callable[[str, str, Dict[str, Any]], Dict[str, Any]]):
        self.mapper = mapper

    def transform(self, source: str, dest: str, record: Dict[str, Any]) -> Dict[str, Any]:
        return self.mapper(source, dest, record)
