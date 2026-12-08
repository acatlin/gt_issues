"""Print the weekly report:  python -m pulse data/2026-w48.csv"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pulse.report import weekly_report
from pulse.survey import load_cafes, load_responses


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m pulse",
        description="Weekly customer pulse for Fernhill Cafés.",
    )
    parser.add_argument("responses", type=Path, help="a weekly survey export, such as data/2026-w48.csv")
    parser.add_argument(
        "--cafes",
        type=Path,
        default=Path("data/cafes.csv"),
        help="the list of cafés (default: data/cafes.csv)",
    )
    args = parser.parse_args(argv)
    report = weekly_report(load_responses(args.responses), load_cafes(args.cafes), source=args.responses.name)
    # "é" and "·" print correctly in every terminal, Git Bash on Windows included.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
