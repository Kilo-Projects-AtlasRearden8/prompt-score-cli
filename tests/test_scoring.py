"""Tests for prompt scoring logic."""

from prompt_score_cli.scoring import MAX_TOTAL, RULES, score_prompt


def test_score_returns_all_rules():
    result = score_prompt("summarize this text")
    assert set(result["scores"].keys()) == set(RULES)
    for rule in RULES:
        assert 0 <= result["scores"][rule] <= 10
    assert result["total"] == sum(result["scores"].values())
    assert result["max_total"] == MAX_TOTAL
    assert 0.0 <= result["percentage"] <= 100.0
    assert result["grade"] in ("A", "B", "C", "D", "F")


def test_empty_prompt_scores_zero():
    result = score_prompt("")
    assert result["total"] == 0
    assert result["percentage"] == 0.0
    assert result["grade"] == "F"


def test_context_rule_detected():
    result = score_prompt("You are a nurse working a night shift in a hospital.")
    assert result["scores"]["context"] > 0


def test_task_rule_detected():
    result = score_prompt("Please summarize the shift handoff notes.")
    assert result["scores"]["task"] > 0


def test_format_rule_detected():
    result = score_prompt("Output the result as a JSON table with bullet points.")
    assert result["scores"]["format"] > 0


def test_example_rule_detected():
    result = score_prompt("Example input: handoff notes. Example output: summary list.")
    assert result["scores"]["example"] > 0


def test_complete_prompt_scores_high():
    prompt = (
        "You are a nurse summarizing shift handoff notes for the incoming nurse. "
        "Your task is to write a clear summary of patient status. "
        "Output the result as a bulleted list, under 100 words. "
        "Example input: morning vitals. Example output: stable, ambulating."
    )
    result = score_prompt(prompt)
    assert result["total"] >= 30
    assert result["grade"] in ("A", "B")
