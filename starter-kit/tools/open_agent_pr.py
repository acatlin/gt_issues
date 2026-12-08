"""Open the practice agent's pull request for assignment 2, part 2.

Run it from the top folder of your pulse repository, on an up-to-date main:

    python tools/open_agent_pr.py

It files an issue for Noor's request about small cafés. Then it plays the part
of a coding agent: it makes a branch, commits a change, pushes it and opens a
pull request that says it closes the issue. The change passes every check.
Your job is to review it against the issue.

It uses git and the GitHub CLI (gh) with your own login, so the issue, the
branch and the pull request appear under your name. The commit's author is
"Practice agent", so you can tell its work apart in the history.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLUG = "small-sample-warning"
AGENT_ENV = {"GIT_AUTHOR_NAME": "Practice agent", "GIT_AUTHOR_EMAIL": "practice-agent@example.invalid"}

# The agent rewrites these two files, so they must still be as the kit shipped them.
KIT_SHA256 = {
    "pulse/report.py": "f554930df9d57da7cbc597a8157c38e55c74ace67fe7569f357900a15dd981fa",
    "tests/test_report.py": "ce5d035d10eaf3c4c1c02700d7174eb02e1d41a9118ab043aca75ac97cbfdc89",
}

ISSUE_TITLE = "Request: show how many answered for each café, and flag cafés with too few answers"

ISSUE_BODY = """\
### Who is it for, and what are they trying to get done?

Noor, head of operations. She reads the weekly report to decide which café needs a visit. Station Rd's score swings from week to week, and she suspects that only a handful of people answer there (`world/inbox/03-noor-small-cafes.md`).

### The change

Each café's line shows how many people answered that week, and warns when there are too few answers to trust the score. The analyst's threshold is "fewer than 30".

### Acceptance criteria

- [ ] Each café's line ends with its number of responses, in the same style as the "All cafés" line, for example `(23 responses)`.
- [ ] A café with fewer than 30 responses also shows `too few to trust` at the end of its line.
- [ ] A café with exactly 30 responses is not flagged.
- [ ] Every other part of the report is unchanged, including how scores are shown.
- [ ] Tests cover a café below the threshold, one exactly at it and one above it.

### Out of scope

How the score is calculated or displayed. Any change to the data files.

### Who asked

Noor, Thursday 3 December 2026.
"""

PR_TITLE = "Show response counts per café and flag small samples"

PR_BODY = """\
Closes #{issue}

## What changed

Each café's line now shows how many responses it had, and cafés with fewer than 30 responses are flagged with `too few to trust`. I also made scores show one decimal place, so that small week-to-week changes are visible.

## Why

Noor can't tell whether a swing in Station Rd's score means anything, because the report doesn't say how few people answered.

## How I checked

- Added tests for a café with 2 responses (flagged) and one with 45 (not flagged).
- `python -m pytest`: all tests pass. All existing tests still pass unchanged.
- `python -m pulse data/2026-w48.csv` shows the counts, and Station Rd is flagged.

## Acceptance criteria

- [x] Each café's line ends with its number of responses.
- [x] A café with fewer than 30 responses shows `too few to trust`.
- [x] A café with exactly 30 responses is not flagged.
- [x] Every other part of the report is unchanged.
- [x] Tests cover a café below, at and above the threshold.

---
Opened by the practice agent (`tools/open_agent_pr.py`) for assignment 2.
"""

REPORT_PY = r'''"""The weekly report that goes to Noor and the café managers."""

from __future__ import annotations

from pulse.metrics import is_detractor, is_promoter, scores_by_cafe
from pulse.survey import Response

TOO_FEW = 30
"""Fewer responses than this and a café's score is too noisy to trust."""


def precise_nps(scores: list[int]) -> float:
    """Net Promoter Score to one decimal place, so that small changes show up."""
    promoters = sum(1 for score in scores if is_promoter(score))
    detractors = sum(1 for score in scores if is_detractor(score))
    return round(100 * (promoters - detractors) / len(scores), 1)


def weekly_report(responses: list[Response], cafes: list[str], source: str) -> str:
    """Plain-text report: the NPS for all cafés together, then one line per café."""
    every_score = [response.score for response in responses]
    lines = [
        "Fernhill Cafés · customer pulse",
        f"Source: {source}",
        "",
        f"All cafés     NPS {precise_nps(every_score):+.1f}   ({len(every_score)} responses)",
        "",
    ]
    groups = scores_by_cafe(responses)
    for cafe in cafes:
        scores = groups.get(cafe, [])
        line = f"{cafe:<13} NPS {precise_nps(scores):+.1f}   ({len(scores)} responses)"
        if len(scores) <= TOO_FEW:
            line += "   too few to trust"
        lines.append(line)
    return "\n".join(lines)
'''

TEST_REPORT_PY = r'''from datetime import date

from pulse.report import weekly_report
from pulse.survey import Response

DAY = date(2026, 11, 23)
RESPONSES = [
    Response(DAY, "Mill Lane", 10, "Great flat white"),
    Response(DAY, "Mill Lane", 10, ""),
    Response(DAY, "Riverside", 8, ""),
    Response(DAY, "Riverside", 2, "Waited twenty minutes"),
]


def test_report_names_the_source_file():
    report = weekly_report(RESPONSES, ["Mill Lane", "Riverside"], source="2026-w48.csv")
    assert "Source: 2026-w48.csv" in report


def test_report_gives_the_overall_score_and_count():
    report = weekly_report(RESPONSES, ["Mill Lane", "Riverside"], source="2026-w48.csv")
    assert "All cafés     NPS +25.0   (4 responses)" in report


def test_report_has_one_line_per_cafe_in_the_given_order():
    report = weekly_report(RESPONSES, ["Riverside", "Mill Lane"], source="2026-w48.csv")
    cafe_lines = [line for line in report.splitlines() if line.startswith(("Riverside", "Mill Lane"))]
    assert cafe_lines == [
        "Riverside     NPS -50.0   (2 responses)   too few to trust",
        "Mill Lane     NPS +100.0   (2 responses)   too few to trust",
    ]


def test_a_cafe_with_few_responses_is_flagged():
    report = weekly_report(RESPONSES, ["Riverside"], source="2026-w48.csv")
    assert "Riverside     NPS -50.0   (2 responses)   too few to trust" in report.splitlines()


def test_a_cafe_with_enough_responses_is_not_flagged():
    many = [Response(DAY, "Harbour St", 10, "") for _ in range(45)]
    report = weekly_report(many, ["Harbour St"], source="2026-w48.csv")
    assert "Harbour St    NPS +100.0   (45 responses)" in report.splitlines()
'''


def run(*args: str, env: dict[str, str] | None = None) -> str:
    """Run a command in the repository and return what it printed, or stop with its error."""
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", env=env)
    if result.returncode != 0:
        message = (result.stderr or result.stdout).strip()
        sys.exit(f"This command failed: {' '.join(args)}\n{message}")
    return result.stdout.strip()


def normalised_sha256(path: Path) -> str:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def preflight() -> None:
    """Stop with a plain explanation unless the repository is ready for the agent."""
    if not (ROOT / "pulse" / "report.py").is_file():
        sys.exit("Run this from your pulse repository: python tools/open_agent_pr.py")
    for tool in ("git", "gh"):
        if shutil.which(tool) is None:
            sys.exit(f"{tool} is not installed, or not on your PATH. See the course's setup page.")
    run("gh", "auth", "status")
    if run("git", "status", "--porcelain"):
        sys.exit("You have uncommitted changes. Commit them on a branch, or undo them, then run this again.")
    branch = run("git", "branch", "--show-current")
    if branch != "main":
        sys.exit(f"You are on '{branch}'. Switch first:  git switch main")
    run("git", "fetch", "origin")
    if run("git", "rev-parse", "HEAD") != run("git", "rev-parse", "origin/main"):
        sys.exit("Your main is not the same as GitHub's. Bring it up to date first:  git pull")
    for name, expected in KIT_SHA256.items():
        if normalised_sha256(ROOT / name) != expected:
            sys.exit(
                f"{name} has changed since the kit. The practice agent's change is written for the kit's "
                "version, so run this before part 3 (Noor's week). Ask your instructor if you are stuck."
            )
    pulls = json.loads(run("gh", "pr", "list", "--state", "all", "--limit", "200", "--json", "headRefName,url"))
    for pull in pulls:
        if pull["headRefName"].endswith(SLUG):
            sys.exit(f"The practice agent has already opened its pull request: {pull['url']}")


def write_temp(text: str) -> str:
    handle = tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".md", delete=False)
    with handle:
        handle.write(text)
    return handle.name


def main() -> int:
    preflight()

    issue_url = run("gh", "issue", "create", "--title", ISSUE_TITLE, "--label", "enhancement",
                    "--body-file", write_temp(ISSUE_BODY))
    issue = issue_url.rstrip("/").rsplit("/", 1)[-1]
    print(f"Filed issue #{issue}: {issue_url}")

    branch = f"{issue}-{SLUG}"
    run("git", "switch", "-c", branch)
    (ROOT / "pulse" / "report.py").write_text(REPORT_PY, encoding="utf-8", newline="\n")
    (ROOT / "tests" / "test_report.py").write_text(TEST_REPORT_PY, encoding="utf-8", newline="\n")
    run("git", "add", "pulse/report.py", "tests/test_report.py")
    run("git", "commit", "-m", PR_TITLE, "-m", f"Refs #{issue}", env={**os.environ, **AGENT_ENV})
    run("git", "push", "-u", "origin", branch)
    pr_url = run("gh", "pr", "create", "--base", "main", "--head", branch, "--title", PR_TITLE,
                 "--body-file", write_temp(PR_BODY.format(issue=issue)))
    run("git", "switch", "main")

    print(f"The practice agent opened a pull request for issue #{issue}: {pr_url}")
    print("Its checks are running now. Review it against the issue, as assignment 2, part 2 describes.")
    print(f"To try the change on your machine:  gh pr checkout {pr_url.rsplit('/', 1)[-1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
