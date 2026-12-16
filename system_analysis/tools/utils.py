"""Hjälpfunktioner för att spara och läsa filer"""

import json
from pathlib import Path

def save_json(data, file_path):
    """Spara en dict eller list som en JSON-fil."""
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def load_json(file_path):
    """Läs en JSON-fil och return innehållet."""
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)
