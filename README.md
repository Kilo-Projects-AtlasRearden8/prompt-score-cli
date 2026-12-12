# prompt-score-cli

A friendly, local-first Python CLI that scores your saved AI prompts against four
clarity rules — context, task, format, and example — then stores them locally and
lets you export to CSV. No API keys, no network, no cloud. Built and published by
**Asdale Dynamics, LLC**.

## Who this is for

You write AI prompts but aren't sure if they're clear before you send them, so
you guess, retry, and lose the good ones. Maybe you're a nurse summarizing shift
notes, a KDP author drafting book blurbs, a small-business owner writing emails,
or just someone learning AI from *The Massive AI Manual*. This tool gives you an
objective, plain-English score and a place to keep the prompts that actually work
— offline, private, and free.

## The four clarity rules

Your prompt is scored 0–10 on each rule, for a total of 0–40, shown as a
percentage and a letter grade (A–F):

| Rule | What it looks for |
|------|-------------------|
| Context | Who it's for, background, role or persona, setting |
| Task | The specific action the model should perform |
| Format | Expected output shape (list, table, JSON, length, etc.) |
| Example | An example input/output pair or illustration |

Scoring is heuristic (keyword- and structure-based) so it works fully offline
with no API keys. Think of it as a friendly second pair of eyes, not a grade on
your worth.

## Usage

Install from this folder:

```bash
pip install .
```

Score a prompt:

```bash
prompt-score "You are a nurse. Summarize shift handoff notes as a bulleted list, under 100 words."
```

Score and save it locally:

```bash
prompt-score save "You are a nurse. Summarize shift handoff notes as a bulleted list." --tags nursing,handoff
```

List your saved prompts (newest first):

```bash
prompt-score list
```

Export your saved prompts to CSV:

```bash
prompt-score export --out prompts.csv
```

Use a custom storage file instead of the default
`~/.prompt_score_cli/prompts.json`:

```bash
PROMPT_SCORE_DATA=/tmp/my-prompts.json prompt-score save "draft an email" --tags work
```

Or run without installing:

```bash
PYTHONPATH=. python3 -m prompt_score_cli score "<prompt>"
```

## Example output

```
Total: 37/40  92.5%  Grade: A
A (92.5%) - Excellent clarity - this prompt is well-formed.
  Context  : 10/10
  Task     : 7/10
  Format   : 10/10
  Example  : 10/10
```

## Tests

Run the test suite offline:

```bash
python3 -m pytest
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. Built and published by
Asdale Dynamics, LLC.
