# prompt-score-cli

A local-first Python CLI that scores saved AI prompts against four clarity rules
(context, task, format, example), stores them in local JSON, and exports to CSV.
No API keys, no network, no cloud. Built and published by **Asdale Dynamics, LLC**.

## Problem it solves

Beginner AI writers guess which prompts work and lose the good ones. This tool
gives an objective, plain-English clarity score and a place to keep prompts that
work - offline, private, and free.

## Usage

Install from the current folder:

```bash
pip install .
```

Score a prompt:

```bash
prompt-score "You are a nurse. Summarize shift handoff notes as a bulleted list."
```

Score and save locally:

```bash
prompt-score save "You are a nurse. Summarize shift handoff notes as a bulleted list." --tags nursing,handoff
```

List saved prompts (newest first):

```bash
prompt-score list
```

Export saved prompts to CSV:

```bash
prompt-score export --out prompts.csv
```

Run with a custom storage file:

```bash
PROMPT_SCORE_DATA=/tmp/my-prompts.json prompt-score save "draft an email" --tags work
```

## How scoring works

Each prompt is scored 0-10 on four rules:

| Rule | What it checks |
|------|----------------|
| context | Who the prompt is for, background, role/persona, setting |
| task | The specific action the model should perform |
| format | Expected output shape (list, table, JSON, length, etc.) |
| example | Example input/output pair or illustration |

Total is 0-40, shown as a percentage and letter grade (A-F), plus a short
summary. Scoring is heuristic and runs fully offline.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. Built and published by
Asdale Dynamics, LLC.
