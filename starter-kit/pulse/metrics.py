"""Net Promoter Score and the counts behind it.

Every survey asks one question: "How likely is it that you would recommend
Fernhill to a friend or colleague?", answered from 0 to 10.

- Promoters answer 9 or 10.
- Passives answer 7 or 8.
- Detractors answer 0 to 6.

Net Promoter Score (NPS) is the percentage of promoters minus the percentage
of detractors, so it runs from -100 (everyone a detractor) to +100 (everyone
a promoter). Passives count in the total but in neither group.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from pulse.survey import Response


def is_promoter(score: int) -> bool:
    """True for a promoter's score."""
    return score > 9


def is_detractor(score: int) -> bool:
    """True for a detractor's score."""
    return score <= 6


def nps(scores: list[int]) -> int:
    """Net Promoter Score of a list of scores, rounded to a whole number."""
    promoters = sum(1 for score in scores if is_promoter(score))
    detractors = sum(1 for score in scores if is_detractor(score))
    return round(100 * (promoters - detractors) / len(scores))


def scores_by_cafe(responses: Iterable[Response]) -> dict[str, list[int]]:
    """Group the scores by café, keeping the order in which they were read."""
    groups: dict[str, list[int]] = defaultdict(list)
    for response in responses:
        groups[response.cafe].append(response.score)
    return dict(groups)
