"""Command-line interface for prompt-score-cli.

Commands:
    score <prompt>        Score a prompt and print the result.
    save <prompt> [--tags a,b]  Score and store a prompt locally.
    list                  List stored prompts, newest first.
    export --out file.csv Export stored prompts to CSV.
"""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from .scoring import RULES, score_prompt
from .storage import data_path, list_prompts, save_prompt
from .export import export_csv


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="prompt-score",
        description="Score AI prompts for clarity and store them locally.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_score = sub.add_parser("score", help="Score a prompt and print results.")
    p_score.add_argument("prompt", help="Prompt text to score.")
    p_score.add_argument(
        "--tags", default="", help="Comma-separated tags (save only)."
    )

    p_save = sub.add_parser("save", help="Score and save a prompt locally.")
    p_save.add_argument("prompt", help="Prompt text to score and save.")
    p_save.add_argument(
        "--tags", default="", help="Comma-separated tags."
    )
    p_save.add_argument(
        "--data", default=None, help="Storage file path (default: %s)" % data_path()
    )

    parser_list = sub.add_parser("list", help="List saved prompts, newest first.")
    parser_list.add_argument(
        "--data", default=None, help="Storage file path (default: %s)" % data_path()
    )

    p_export = sub.add_parser("export", help="Export saved prompts to CSV.")
    p_export.add_argument("--out", required=True, help="Output CSV file path.")
    p_export.add_argument(
        "--data", default=None, help="Storage file path (default: %s)" % data_path()
    )

    return parser


def _format_result(result: dict) -> str:
    lines = [f"Total: {result['total']}/{result['max_total']}  "
             f"{result['percentage']}%  Grade: {result['grade']}"]
    lines.append(result["summary"])
    for rule in RULES:
        lines.append(f"  {rule.capitalize():9s}: {result['scores'][rule]}/10")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "score":
        result = score_prompt(args.prompt)
        print(_format_result(result))
        return 0

    if args.command == "save":
        result = score_prompt(args.prompt)
        tags = [t.strip() for t in args.tags.split(",") if t.strip()] if args.tags else []
        entry = save_prompt(args.prompt, result, tags=tags, path=args.data)
        print(_format_result(result))
        print(f"Saved ({entry['id']}) to {args.data or data_path()}")
        return 0

    if args.command == "list":
        entries = list_prompts(args.data)
        if not entries:
            print("No saved prompts yet. Use 'prompt-score save <prompt>'.")
            return 0
        for entry in entries:
            scores = entry.get("scores", {})
            print(
                f"{entry['created_at'][:10]}  {entry['grade']}  "
                f"{entry['percentage']}%  {entry['total']}/{entry['max_total']}  "
                f"{entry['id'][:8]}  {entry['prompt'][:60]}"
            )
        return 0

    if args.command == "export":
        entries = list_prompts(args.data)
        count = export_csv(entries, args.out)
        print(f"Exported {count} prompt(s) to {args.out}")
        return 0

    parser.print_help(sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
