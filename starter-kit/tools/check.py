"""Check your pulse repository before you hand in an assignment.

    python tools/check.py a1
    python tools/check.py a2
    python tools/check.py a3

Run it from the top folder of your repository. It reads your code, your git
history and your issues and pull requests on GitHub (through the gh CLI), and
prints one line per check:

    [PASS]  done
    [WARN]  worth a look, but it doesn't stop you handing in
    [FAIL]  must be fixed before you hand in

It changes nothing. It can't judge quality: the rubric does that.
"""

from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLOSES = re.compile(r"\b(close[sd]?|fix(e[sd])?|resolve[sd]?)\s+#(\d+)", re.IGNORECASE)
AGENT_MARK = "Opened by the practice agent"
results: list[tuple[str, str]] = []


def report(status: str, message: str) -> None:
    results.append((status, message))
    print(f"[{status}]  {message}")


def run(*args: str) -> tuple[int, str]:
    try:
        done = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    except FileNotFoundError:
        return 127, f"{args[0]} is not installed"
    return done.returncode, (done.stdout if done.returncode == 0 else done.stderr).strip()


class GitHubUnreachable(Exception):
    """gh could not reach GitHub, so a missing answer would say nothing about your work."""


# How gh reports a network failure, as opposed to an answer it got from GitHub.
NETWORK_ERROR = re.compile(
    r"TLS handshake timeout|i/o timeout|dial tcp|connection (reset|refused)|no such host"
    r"|error connecting to|context deadline exceeded|unexpected EOF|timed out",
    re.IGNORECASE,
)


def gh_json(*args: str) -> object | None:
    for attempt in range(3):
        code, out = run("gh", *args)
        if code == 0 or not NETWORK_ERROR.search(out):
            break
        time.sleep(2 * (attempt + 1))
    else:
        raise GitHubUnreachable(out.splitlines()[0] if out else "no answer")
    if code != 0:
        return None
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        return None


def python_report(*args: str) -> str:
    code, out = run(sys.executable, "-X", "utf8", "-m", "pulse", *args)
    return out if code == 0 else ""


def tests_pass() -> bool:
    code, out = run(sys.executable, "-m", "pytest", "-q")
    last = out.splitlines()[-1] if out else "no output"
    report("PASS" if code == 0 else "FAIL", f"the tests pass ({last})" if code == 0 else f"the tests fail: {last}")
    return code == 0


def common() -> dict | None:
    """Checks every assignment shares. Returns the repository's details, or None."""
    code, out = run("gh", "auth", "status")
    if code != 0:
        # Offline, gh auth status calls the token invalid, so ask GitHub directly.
        code, out = run("gh", "api", "rate_limit")
        if code != 0 and NETWORK_ERROR.search(out):
            raise GitHubUnreachable(out.splitlines()[0])
    if code != 0:
        report("FAIL", "gh is not signed in: run gh auth login")
        return None
    repo = gh_json("repo", "view", "--json", "nameWithOwner,visibility,defaultBranchRef,url")
    if not isinstance(repo, dict):
        report("FAIL", "this folder is not a GitHub repository that gh can see (run it from your pulse repository)")
        return None
    report("PASS", f"repository {repo['url']}")
    if repo["visibility"] != "PUBLIC":
        report("WARN", "the repository is not public, so rulesets and required form fields need a paid plan")
    run("git", "fetch", "origin", "--quiet")
    _, branch = run("git", "branch", "--show-current")
    _, local = run("git", "rev-parse", "main")
    _, remote = run("git", "rev-parse", "origin/main")
    if local == remote:
        report("PASS", "local main is the same as GitHub's")
    else:
        report("WARN", "local main differs from GitHub's: git switch main, then git pull")
    if branch != "main":
        report("WARN", f"you are on '{branch}', so the code checks read that branch, not main")
    return repo


def merged_prs() -> list[dict]:
    pulls = gh_json("pr", "list", "--state", "merged", "--limit", "100", "--json",
                    "number,title,body,headRefName,closingIssuesReferences,statusCheckRollup,author")
    return pulls if isinstance(pulls, list) else []


def calls_with_constant(folder: str, function: str, value: int) -> bool:
    """True if any test file calls function(value), such as is_promoter(9)."""
    for path in (ROOT / folder).glob("test_*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if (isinstance(node, ast.Call) and getattr(node.func, "id", "") == function and node.args
                    and isinstance(node.args[0], ast.Constant) and node.args[0].value == value):
                return True
    return False


def check_a1() -> None:
    if not common():
        return
    tests_pass()
    sys.path.insert(0, str(ROOT))
    from pulse.metrics import is_promoter

    if is_promoter(9) and is_promoter(10) and not is_promoter(8):
        report("PASS", "9 and 10 count as promoters, 8 does not")
    else:
        report("FAIL", "the promoter rule still disagrees with the definition in pulse/metrics.py")
    if calls_with_constant("tests", "is_promoter", 9):
        report("PASS", "a test checks that 9 is a promoter")
    else:
        report("FAIL", "no test calls is_promoter(9)")
    harbour = [line for line in python_report("data/2026-w48.csv").splitlines() if line.startswith("Harbour St")]
    if harbour and "+60" in harbour[0]:
        report("PASS", f"the week 48 report reads: {harbour[0].strip()}")
    else:
        report("FAIL", f"Harbour St's line is not right yet: {harbour[0].strip() if harbour else 'missing'}")

    closed = gh_json("issue", "list", "--state", "closed", "--label", "bug", "--limit", "50", "--json",
                     "number,title,stateReason,closedByPullRequestsReferences,comments")
    closed = closed if isinstance(closed, list) else []
    by_pr = [issue for issue in closed if issue["closedByPullRequestsReferences"]]
    if not by_pr:
        report("FAIL", "no closed bug issue was closed by a pull request (use Closes #<number> in the body)")
        return
    issue = by_pr[0]
    report("PASS", f"issue #{issue['number']} was closed by pull request "
                   f"#{issue['closedByPullRequestsReferences'][0]['number']} ({issue['stateReason'].lower()})")
    body = gh_json("issue", "view", str(issue["number"]), "--json", "body")
    if isinstance(body, dict) and body["body"].count("- [") >= 3:
        report("PASS", "the issue lists at least three acceptance criteria")
    else:
        report("WARN", "the issue has fewer than three acceptance-criteria checkboxes")
    if issue["comments"]:
        report("PASS", "the issue has a comment (your reply to Kofi)")
    else:
        report("FAIL", "no comment on the issue: add your reply to Kofi")
    for pull in merged_prs():
        if any(ref["number"] == issue["number"] for ref in pull["closingIssuesReferences"]):
            if pull["headRefName"].startswith(f"{issue['number']}-"):
                report("PASS", f"branch '{pull['headRefName']}' starts with the issue number")
            else:
                report("WARN", f"branch '{pull['headRefName']}' does not start with {issue['number']}-")
            checks = [c.get("conclusion") for c in pull["statusCheckRollup"]]
            if checks and all(c == "SUCCESS" for c in checks):
                report("PASS", "every check on the pull request passed")
            else:
                report("WARN", f"the pull request's checks were not all green: {checks}")
            if "how i checked" in pull["body"].lower():
                report("PASS", "the pull request has a 'How I checked' section")
            else:
                report("WARN", "the pull request has no 'How I checked' section")


def workflow_has_report_job() -> bool:
    text = (ROOT / ".github" / "workflows" / "tests.yml").read_text(encoding="utf-8")
    job = re.search(r"^  report:\s*$(.*?)(?=^  \S|\Z)", text, re.MULTILINE | re.DOTALL)
    return bool(job and re.search(r"^\s+needs:\s*\[?\s*tests\s*\]?\s*$", job.group(1), re.MULTILINE))


def check_a2() -> None:
    repo = common()
    if not repo:
        return
    tests_pass()
    if workflow_has_report_job():
        report("PASS", "the workflow has a report job that needs tests")
    else:
        report("FAIL", "no 'report' job with 'needs: tests' in .github/workflows/tests.yml")

    branch = repo["defaultBranchRef"]["name"]
    rules = gh_json("api", f"repos/{repo['nameWithOwner']}/rules/branches/{branch}")
    rules = rules if isinstance(rules, list) else []
    kinds = {rule["type"] for rule in rules}
    contexts = {check["context"] for rule in rules if rule["type"] == "required_status_checks"
                for check in rule["parameters"]["required_status_checks"]}
    if "pull_request" in kinds:
        report("PASS", "a ruleset requires a pull request before merging into main")
    else:
        report("FAIL", "no active ruleset requires a pull request on main")
    if {"tests", "report"} <= contexts:
        report("PASS", "the ruleset requires the tests and report checks")
    else:
        report("FAIL", f"the ruleset must require the checks 'tests' and 'report' (it requires {sorted(contexts) or 'none'})")

    pulls = gh_json("pr", "list", "--state", "all", "--limit", "100", "--json",
                    "number,state,body,headRefName,reviews,comments")
    pulls = pulls if isinstance(pulls, list) else []
    agent = [pull for pull in pulls if AGENT_MARK in pull["body"] or pull["headRefName"].endswith("small-sample-warning")]
    if not agent:
        report("FAIL", "the practice agent's pull request is missing: run python tools/open_agent_pr.py")
    else:
        pull = agent[0]
        reviewed = [r for r in pull["reviews"] if len(r.get("body", "")) > 40] + \
                   [c for c in pull["comments"] if len(c.get("body", "")) > 40]
        report("PASS" if reviewed else "FAIL",
               f"pull request #{pull['number']} has a written review" if reviewed
               else f"pull request #{pull['number']} has no written review yet")
        report("PASS" if pull["state"] == "MERGED" else "WARN",
               f"pull request #{pull['number']} is {pull['state'].lower()}")
        if AGENT_MARK in pull["body"] and "unchanged." in pull["body"]:
            report("WARN", "the agent's body still says existing tests are unchanged: is that true?")

    sys.path.insert(0, str(ROOT))
    from datetime import date

    from pulse.report import weekly_report
    from pulse.survey import Response

    def line_for(n: int) -> str:
        responses = [Response(date(2026, 11, 23), "Old Market", 10, "")] * n
        return weekly_report(responses, ["Old Market"], source="test.csv").splitlines()[-1]

    try:
        below, at = line_for(29), line_for(30)
    except Exception as error:  # the student may have changed weekly_report's signature
        report("WARN", f"could not call weekly_report to test the boundary at 30 ({error})")
    else:
        if "too few to trust" in below and "too few to trust" not in at:
            report("PASS", "29 responses are flagged and exactly 30 are not")
        else:
            report("FAIL", f"the small-sample flag is wrong at the boundary: 29 gives '{below}', 30 gives '{at}'")
    if re.search(r"NPS [+-]\d+\.\d", python_report("data/2026-w48.csv")):
        report("FAIL", "the report shows scores with decimals; the issue said to leave how scores are shown alone")
    top = "\n".join(python_report("data/2026-w48.csv").splitlines()[:4])
    if "23" in top and "29" in top and "November" in top:
        report("PASS", "the top of the report names the week's dates")
    else:
        report("FAIL", "the top of the week 48 report does not show the dates 23 to 29 November")

    open_issues = gh_json("issue", "list", "--state", "open", "--limit", "100", "--json", "number,title,body")
    parents = []
    for issue in open_issues if isinstance(open_issues, list) else []:
        if "```mermaid" in issue["body"]:
            detail = gh_json("issue", "view", str(issue["number"]), "--json", "subIssues")
            count = detail["subIssues"]["totalCount"] if isinstance(detail, dict) else 0
            parents.append((issue["number"], count))
    if not parents:
        report("FAIL", "no open issue holds a Mermaid diagram (the manager-packs parent)")
        return
    number, count = max(parents, key=lambda item: item[1])
    report("PASS" if 4 <= count <= 7 else "WARN", f"parent issue #{number} has {count} sub-issues (aim for 4 to 7)")
    children = gh_json("issue", "list", "--state", "all", "--limit", "200", "--json", "number,blockedBy")
    blocked = sum(1 for child in (children if isinstance(children, list) else []) if child["blockedBy"]["totalCount"])
    report("PASS" if blocked >= 2 else "FAIL", f"{blocked} issues have 'blocked by' links (at least 2 expected)")


def check_a3() -> None:
    if not common():
        return
    tests_pass()
    report("PASS" if (ROOT / "docs" / "agents").is_dir() else "FAIL",
           "docs/agents/ exists (the skills are configured)" if (ROOT / "docs" / "agents").is_dir()
           else "docs/agents/ is missing: run the setup skill (part 1)")
    labels = gh_json("label", "list", "--limit", "100", "--json", "name")
    names = {label["name"] for label in labels} if isinstance(labels, list) else set()
    report("PASS" if "ready-for-agent" in names else "FAIL",
           "the ready-for-agent label exists" if "ready-for-agent" in names else "the ready-for-agent label is missing")

    # A ticket is an issue labelled ready-for-agent, as /to-tickets publishes it. Counting only
    # pull requests that close a ticket leaves out earlier work that also mentions Claude.
    agent_prs = []
    labels_of: dict[int, set[str]] = {}
    for pull in merged_prs():
        tickets = [ref["number"] for ref in pull["closingIssuesReferences"]]
        for number in tickets:
            if number not in labels_of:
                issue = gh_json("issue", "view", str(number), "--json", "labels")
                labels_of[number] = {label["name"] for label in issue["labels"]} if isinstance(issue, dict) else set()
        if not any("ready-for-agent" in labels_of[number] for number in tickets):
            continue
        commits = gh_json("pr", "view", str(pull["number"]), "--json", "commits")
        trailers = " ".join(c["messageBody"] for c in commits["commits"]) if isinstance(commits, dict) else ""
        if "claude" in (trailers + pull["body"]).lower():
            agent_prs.append(pull["number"])
    report("PASS" if len(agent_prs) >= 3 else "FAIL",
           f"{len(agent_prs)} merged pull requests from Claude Code close a ready-for-agent ticket (at least 3 expected)")

    table = (ROOT / "evals" / "eval-table.md").read_text(encoding="utf-8")
    rows = [line for line in table.splitlines() if re.match(r"\|\s*#\d+\s*\|\s*#\d+", line) and "#0 " not in line]
    report("PASS" if len(rows) >= 3 else "FAIL", f"evals/eval-table.md has {len(rows)} rows (at least 3 expected)")
    if re.search(r"pass rate[^\n]*\d+\s+of\s+\d+", table, re.IGNORECASE):
        report("PASS", "the eval table's summary gives a pass rate")
    else:
        report("FAIL", "fill in the eval table's summary, including the pass rate")
    notes = (ROOT / "evals" / "trace-notes.md").read_text(encoding="utf-8")
    words = len(re.sub(r"<!--.*?-->", "", notes, flags=re.DOTALL).split())
    report("PASS" if words >= 300 else "FAIL", f"evals/trace-notes.md has about {words} words (at least 300 expected)")
    comparison = (ROOT / "evals" / "ticket-comparison.md").read_text(encoding="utf-8")
    report("PASS" if "[...]" not in comparison else "FAIL",
           "evals/ticket-comparison.md is filled in" if "[...]" not in comparison
           else "evals/ticket-comparison.md still has the template's placeholders")
    code, log = run("git", "log", "--format=%H", "--", "CLAUDE.md", ".github/ISSUE_TEMPLATE")
    report("PASS" if code == 0 and len(log.splitlines()) >= 3 else "WARN",
           "CLAUDE.md or the issue forms changed since the skills were configured (part 7)"
           if len(log.splitlines()) >= 3 else "no change to CLAUDE.md or the issue forms after part 1 yet (part 7)")


def main() -> int:
    checks = {"a1": check_a1, "a2": check_a2, "a3": check_a3}
    if len(sys.argv) != 2 or sys.argv[1] not in checks:
        print("Usage: python tools/check.py a1|a2|a3")
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        checks[sys.argv[1]]()
    except GitHubUnreachable as error:
        report("FAIL", f"could not reach GitHub, so the checks stopped here ({error}). Run it again in a minute.")
    fails = sum(1 for status, _ in results if status == "FAIL")
    warns = sum(1 for status, _ in results if status == "WARN")
    print(f"\n{fails} to fix, {warns} to look at." if fails or warns else "\nEverything checked passes.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
