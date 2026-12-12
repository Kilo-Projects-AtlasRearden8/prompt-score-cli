"""Prompt clarity scoring logic.

Scores a prompt on four clarity rules, each worth 0-10 points:

* context  - who the prompt is for, background, role/persona, setting
* task     - the specific action the model should perform
* format   - the expected output shape (list, table, JSON, length, etc.)
* example  - an example input/output pair or illustration

Total is 0-40, plus a percentage and letter grade. All scoring is
heuristic (keyword/structure based) so it works fully offline with no
API keys.
"""

from __future__ import annotations

import re
from typing import Dict, List

RULES: List[str] = ["context", "task", "format", "example"]
MAX_PER_RULE = 10
MAX_TOTAL = MAX_PER_RULE * len(RULES)

# Context signals: role, audience, setting, persona, background.
_CONTEXT_HINTS = (
    "you are", "act as", "role", "persona", "audience", "background",
    "context", "setting", "as a", "for nurses", "for a nurse", "patient",
    "shift", "hospital", "clinic", "beginner", "expert", "customer",
)

# Task signals: action verbs and task-framing phrases.
_TASK_HINTS = (
    "summarize", "write", "draft", "create", "analyze", "list", "explain",
    "convert", "generate", "review", "compare", "rewrite", "edit", "format",
    "your task", "you will", "please", "task:", "goal:", "objective:",
)

# Format signals: output shape, container, length, structure.
_FORMAT_HINTS = (
    "format", "table", "list", "bullet", "bullets", "json", "csv", "xml",
    "paragraph", "paragraphs", "steps", "numbered", "output", "length",
    "words", "characters", "in the form", "as a", "template", "structure",
)

# Example signals: sample input/output pairs, "for instance", e.g.
_EXAMPLE_HINTS = (
    "example", "examples", "e.g.", "for instance", "for example", "sample",
    "such as", "input:", "output:", "i.e.", "say", "like this",
)


def _count_hints(text: str, hints: tuple) -> int:
    """Count distinct hint patterns found in text (case-insensitive)."""
    found = 0
    for hint in hints:
        if re.search(re.escape(hint), text):
            found += 1
    return found


def _score_rule(text: str, hints: tuple) -> int:
    """Score a single rule from 0 to MAX_PER_RULE based on hint density."""
    found = _count_hints(text, hints)
    # Logarithmic-ish diminishing returns: 1 hint -> ~3, 2 -> ~6, 3+ -> 10.
    if found == 0:
        return 0
    if found == 1:
        return 4
    if found == 2:
        return 7
    return MAX_PER_RULE


def _has_multiline_example(text: str) -> bool:
    """Detect a concrete input/output example block."""
    return bool(
        re.search(r"(input|example)[:\s]*\n", text)
        or re.search(r"output[:\s]*\n", text)
    )


def score_prompt(text: str) -> Dict[str, object]:
    """Score ``text`` against the four clarity rules.

    Returns a dict with per-rule scores (0-10), total (0-40), percentage
    (0-100), letter grade, and a short summary line.
    """
    lowered = text.lower()
    scores: Dict[str, int] = {}
    scores["context"] = _score_rule(lowered, _CONTEXT_HINTS)
    scores["task"] = _score_rule(lowered, _TASK_HINTS)
    scores["format"] = _score_rule(lowered, _FORMAT_HINTS)
    scores["example"] = _score_rule(lowered, _EXAMPLE_HINTS)
    if _has_multiline_example(lowered) and scores["example"] < MAX_PER_RULE:
        scores["example"] = MAX_PER_RULE

    total = sum(scores.values())
    percentage = round(total / MAX_TOTAL * 100, 1)
    grade = _grade(percentage)

    return {
        "scores": scores,
        "total": total,
        "max_total": MAX_TOTAL,
        "percentage": percentage,
        "grade": grade,
        "summary": _summary(grade, percentage),
    }


def _grade(percentage: float) -> str:
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"


def _summary(grade: str, percentage: float) -> str:
    praise = {
        "A": "Excellent clarity - this prompt is well-formed.",
        "B": "Good clarity - minor tightening will help.",
        "C": "Fair clarity - add more detail to one or more rules.",
        "D": "Weak clarity - several rules are missing.",
        "F": "Unclear - rewrite with context, task, format, and example.",
    }
    return f"{grade} ({percentage}%) - {praise[grade]}"
