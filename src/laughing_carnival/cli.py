"""Command-line interface for Laughing Carnival."""

from __future__ import annotations

import argparse
import json
from typing import Sequence

from .generator import create_act, create_lineup


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="laughing-carnival",
        description="Generate a tiny lineup for a whimsical carnival.",
    )
    parser.add_argument("--theme", help="Optional theme word to shape the act names.")
    parser.add_argument(
        "--lineup",
        type=int,
        default=1,
        help="Number of acts to generate. Defaults to 1.",
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format.",
    )
    parser.add_argument("--seed", type=int, help="Optional seed for reproducible output.")
    return parser


def format_text(lineup: list[dict[str, str]]) -> str:
    lines = []
    for index, act in enumerate(lineup, start=1):
        lines.append(f"{index}. {act['name']} - {act['role']}")
        lines.append(f"   {act['tagline']}")
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.lineup == 1:
        lineup = [create_act(theme=args.theme, seed=args.seed)]
    else:
        lineup = create_lineup(count=args.lineup, theme=args.theme, seed=args.seed)

    if args.format == "json":
        print(json.dumps(lineup, indent=2))
    else:
        print(format_text(lineup))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

