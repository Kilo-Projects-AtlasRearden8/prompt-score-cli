"""Tests for CSV export."""

import csv
import os
import tempfile

from prompt_score_cli.export import export_csv


def test_export_csv_writes_rows(tmp_path):
    dest = str(tmp_path / "out.csv")
    entries = [
        {
            "id": "abc123",
            "created_at": "2026-01-01T00:00:00+00:00",
            "grade": "A",
            "percentage": 100.0,
            "total": 40,
            "max_total": 40,
            "scores": {"context": 10, "task": 10, "format": 10, "example": 10},
            "tags": ["demo"],
            "prompt": "summarize this",
        }
    ]
    count = export_csv(entries, dest)
    assert count == 1
    assert os.path.exists(dest)
    with open(dest, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        rows = list(reader)
    assert len(rows) == 1
    assert rows[0]["prompt"] == "summarize this"
    assert rows[0]["grade"] == "A"
    assert rows[0]["tags"] == "demo"
