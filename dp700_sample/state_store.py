import json
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
STATE_FILE = BASE_DIR / "state.json"


def load_state(default: Any = None) -> Any:
    if not STATE_FILE.exists():
        return default
    with STATE_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_state(state: Any) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with STATE_FILE.open("w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def update_state(**values: Any) -> None:
    state = load_state(default={}) or {}
    state.update(values)
    save_state(state)
