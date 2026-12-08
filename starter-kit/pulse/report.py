"""The weekly report that goes to Noor and the café managers."""

from __future__ import annotations

from pulse.metrics import nps, scores_by_cafe
from pulse.survey import Response


def weekly_report(responses: list[Response], cafes: list[str], source: str) -> str:
    """Plain-text report: the NPS for all cafés together, then one line per café."""
    every_score = [response.score for response in responses]
    lines = [
        "Fernhill Cafés · customer pulse",
        f"Source: {source}",
        "",
        f"All cafés     NPS {nps(every_score):+d}   ({len(every_score)} responses)",
        "",
    ]
    groups = scores_by_cafe(responses)
    for cafe in cafes:
        lines.append(f"{cafe:<13} NPS {nps(groups.get(cafe, [])):+d}")
    return "\n".join(lines)
