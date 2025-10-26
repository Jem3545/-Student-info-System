import json
from pathlib import Path
from typing import List

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
DEFAULT_DB = DATA_DIR / "students.json"

def read_json(path: Path = DEFAULT_DB) -> List[dict]:
    if not path.exists():
        path.write_text("[]", encoding="utf-8")
        return []
    try:
        return json.loads(path.read_text(encoding="utf-8") or "[]")
    except json.JSONDecodeError:
        backup = path.with_suffix(".corrupt.json")
        backup.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        path.write_text("[]", encoding="utf-8")
        return []

def write_json(records: List[dict], path: Path = DEFAULT_DB) -> None:
    path.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
