# STATUS

## What was built

`prompt-score-cli` - a local-first Python CLI that scores saved AI prompts
against four clarity rules (context, task, format, example), stores them in
local JSON, and exports to CSV. No API keys, no network, no cloud. Built and
published by Asdale Dynamics, LLC.

## Files

- idea.md - STEP 0 product decision (VERDICT: BUILD)
- pyproject.toml - package metadata + `prompt-score` console script
- prompt_score_cli/__init__.py - package marker
- prompt_score_cli/__main__.py - enables `python -m prompt_score_cli`
- prompt_score_cli/cli.py - argparse CLI (score/save/list/export)
- prompt_score_cli/scoring.py - clarity scoring logic (offline heuristics)
- prompt_score_cli/storage.py - local JSON save/list
- prompt_score_cli/export.py - CSV export
- tests/test_scoring.py - scoring logic tests
- tests/test_storage.py - storage tests
- tests/test_export.py - CSV export tests
- README.md - usage + scoring explanation, credits Asdale Dynamics, LLC
- LICENSE - MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- STATUS.md - this file
- .gitignore - excludes caches and local data dir

## How to run

```bash
pip install .
prompt-score "You are a nurse. Summarize shift handoff notes as a bulleted list."
prompt-score save "draft an email" --tags work
prompt-score list
prompt-score export --out prompts.csv
```

Or without installing:

```bash
PYTHONPATH=. python3 -m prompt_score_cli score "<prompt>"
```

Set `PROMPT_SCORE_DATA` to use a custom storage file instead of the default
`~/.prompt_score_cli/prompts.json`.

## Verification results

- `python3 -m pytest`: 11 passed (scoring, storage, export).
- CLI smoke test via `python -m prompt_score_cli` and `python -m
  prompt_score_cli.cli`: score, save, list, export all run correctly offline.
- `prompt-score` console script installable via `pip install .` (venv tested;
  PEP 668 blocks user-site install on this system, expected behavior).
- Output CSV contains all expected columns and rows.

## Known gaps

- Scoring is heuristic (keyword/structure based), not LLM-based, so it is an
  approximate clarity signal rather than a guarantee.
- Storage is a single JSON file; no concurrent-write locking or encryption.
- No Python version pin beyond requires-python >= 3.8.
