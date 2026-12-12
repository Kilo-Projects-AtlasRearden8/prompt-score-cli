"""CSV export for stored prompts."""

from __future__ import annotations

import csv
import os
from typing import Dict, List

COLUMNS = [
    "id", "created_at", "grade", "percentage", "total", "max_total",
    "context", "task", "format", "example", "tags", "prompt",
]


def export_csv(entries: List[Dict[str, object]], dest: str) -> int:
    """Write ``entries`` to a CSV file at ``dest``. Returns rows written."""
    directory = os.path.dirname(dest)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        count = 0
        for entry in entries:
            scores = entry.get("scores", {}) or {}
            row = {
                "id": entry.get("id", ""),
                "created_at": entry.get("created_at", ""),
                "grade": entry.get("grade", ""),
                "percentage": entry.get("percentage", ""),
                "total": entry.get("total", ""),
                "max_total": entry.get("max_total", ""),
                "context": scores.get("context", ""),
                "task": scores.get("task", ""),
                "format": scores.get("format", ""),
                "example": scores.get("example", ""),
                "tags": ";".join(entry.get("tags", []) or []),
                "prompt": entry.get("prompt", ""),
            }
            writer.writerow(row)
            count += 1
    return count
