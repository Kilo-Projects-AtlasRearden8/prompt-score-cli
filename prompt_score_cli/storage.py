"""Local JSON storage for scored prompts.

Entries are stored as a JSON list in a single data file. The default
location is ``~/.prompt_score_cli/prompts.json``; override with the
``PROMPT_SCORE_DATA`` environment variable or pass a path explicitly so
tests can use a temporary file.
"""

from __future__ import annotations

import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, List, Optional

DEFAULT_DIR = os.path.join(os.path.expanduser("~"), ".prompt_score_cli")
DEFAULT_PATH = os.path.join(DEFAULT_DIR, "prompts.json")


def data_path() -> str:
    """Resolve the storage file path."""
    return os.environ.get("PROMPT_SCORE_DATA", DEFAULT_PATH)


def _load_raw(path: str) -> List[Dict[str, object]]:
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (json.JSONDecodeError, OSError):
        return []
    if not isinstance(data, list):
        return []
    return [entry for entry in data if isinstance(entry, dict)]


def _save_raw(path: str, entries: List[Dict[str, object]]) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(entries, fh, indent=2, ensure_ascii=False)


def save_prompt(
    prompt: str,
    result: Dict[str, object],
    tags: Optional[List[str]] = None,
    path: Optional[str] = None,
) -> Dict[str, object]:
    """Save a scored prompt and return the stored entry."""
    target = path or data_path()
    entries = _load_raw(target)
    entry: Dict[str, object] = {
        "id": str(uuid.uuid4()),
        "prompt": prompt,
        "scores": result.get("scores", {}),
        "total": result.get("total", 0),
        "max_total": result.get("max_total", 0),
        "percentage": result.get("percentage", 0.0),
        "grade": result.get("grade", "F"),
        "summary": result.get("summary", ""),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "tags": tags or [],
    }
    entries.append(entry)
    _save_raw(target, entries)
    return entry


def list_prompts(path: Optional[str] = None) -> List[Dict[str, object]]:
    """Return all stored entries, newest first."""
    target = path or data_path()
    entries = _load_raw(target)
    return sorted(entries, key=lambda e: e.get("created_at", ""), reverse=True)
