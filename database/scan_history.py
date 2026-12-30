import json
from pathlib import Path
from threading import RLock
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
HISTORY_FILE = DATA_DIR / "scan_history.json"
_LOCK = RLock()


def _ensure_file() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not HISTORY_FILE.exists():
        HISTORY_FILE.write_text("[]", encoding="utf-8")


def get_all() -> list[dict[str, Any]]:
    with _LOCK:
        _ensure_file()
        try:
            data = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
            return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []


def add(record: dict[str, Any]) -> None:
    with _LOCK:
        records = get_all()
        records.insert(0, record)
        _ensure_file()
        HISTORY_FILE.write_text(json.dumps(records, indent=2), encoding="utf-8")


def delete(scan_id: str) -> bool:
    with _LOCK:
        records = get_all()
        updated = [item for item in records if item.get("scan_id") != scan_id]
        if len(updated) == len(records):
            return False
        HISTORY_FILE.write_text(json.dumps(updated, indent=2), encoding="utf-8")
        return True


def clear() -> int:
    with _LOCK:
        count = len(get_all())
        _ensure_file()
        HISTORY_FILE.write_text("[]", encoding="utf-8")
        return count
