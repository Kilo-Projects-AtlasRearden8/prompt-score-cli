"""Tests for local JSON storage."""

import os
import tempfile

from prompt_score_cli.storage import save_prompt, list_prompts, data_path


def test_save_and_list_roundtrip(tmp_path):
    path = str(tmp_path / "prompts.json")
    result = {"scores": {"context": 10, "task": 10, "format": 10, "example": 10},
              "total": 40, "max_total": 40, "percentage": 100.0,
              "grade": "A", "summary": "A (100.0%) - Excellent."}
    entry = save_prompt("hello world", result, tags=["demo"], path=path)
    entries = list_prompts(path)
    assert len(entries) == 1
    assert entries[0]["id"] == entry["id"]
    assert entries[0]["prompt"] == "hello world"
    assert entries[0]["grade"] == "A"
    assert entries[0]["tags"] == ["demo"]


def test_list_newest_first(tmp_path):
    path = str(tmp_path / "prompts.json")
    save_prompt("first", {"scores": {}, "total": 0, "max_total": 40,
                          "percentage": 0.0, "grade": "F", "summary": "x"}, path=path)
    save_prompt("second", {"scores": {}, "total": 0, "max_total": 40,
                           "percentage": 0.0, "grade": "F", "summary": "x"}, path=path)
    entries = list_prompts(path)
    assert entries[0]["prompt"] == "second"
    assert entries[1]["prompt"] == "first"


def test_data_path_default_is_home_based():
    path = data_path()
    assert path.endswith(".prompt_score_cli/prompts.json")
