"""Read the survey export and the list of cafés.

The survey tool exports one CSV file a week with the columns
day, cafe, score and comment. A comment is optional: many people
give a score and leave the comment box empty.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Response:
    """One answer to the survey."""

    day: date
    cafe: str
    score: int
    comment: str


def load_responses(path: str | Path) -> list[Response]:
    """Read every response in a weekly survey export."""
    with open(path, newline="", encoding="utf-8") as handle:
        return [
            Response(
                day=date.fromisoformat(row["day"].strip()),
                cafe=row["cafe"].strip(),
                score=int(row["score"]),
                comment=row["comment"].strip(),
            )
            for row in csv.DictReader(handle)
        ]


def load_cafes(path: str | Path) -> list[str]:
    """Read the names of the cafés, in the order the report lists them."""
    with open(path, newline="", encoding="utf-8") as handle:
        return [row["cafe"].strip() for row in csv.DictReader(handle)]
