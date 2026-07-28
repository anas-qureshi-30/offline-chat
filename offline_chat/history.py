"""Simple JSON-based conversation save/load."""

import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict

from .config import HISTORY_DIR


def save_history(messages: List[Dict[str, str]], name: str | None = None) -> Path:
    if not name:
        name = datetime.now().strftime("chat_%Y%m%d_%H%M%S")
    if not name.endswith(".json"):
        name += ".json"
    path = HISTORY_DIR / name
    path.write_text(json.dumps(messages, indent=2), encoding="utf-8")
    return path


def load_history(name: str) -> List[Dict[str, str]]:
    if not name.endswith(".json"):
        name += ".json"
    path = HISTORY_DIR / name
    if not path.exists():
        raise SystemExit(f"No saved chat found at: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def list_saved_chats() -> List[Path]:
    return sorted(HISTORY_DIR.glob("*.json"))
