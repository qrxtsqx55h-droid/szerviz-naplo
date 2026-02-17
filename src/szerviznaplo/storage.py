import json
from pathlib import Path
from .models import Bejegyzes

class JsonTarolo:
    def __init__(self, fajl: Path) -> None:
        """
        :type fajl: Path
        """
        self.fajl = fajl


    def betolt(self) -> list[Bejegyzes]:
        if not self.fajl.exists():
            return []
        with open(self.fajl, "r", encoding='utf-8') as f:
            data = json.load(f)
        return [Bejegyzes.from_dict(elem) for elem in data]


    def ment(self, bejegyzesek: list[Bejegyzes]) -> None:
        self.fajl.parent.mkdir(parents=True, exist_ok=True)
        data = []

        for b in bejegyzesek:
            data.append(b.to_dict())

        with open(self.fajl, "w", encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

