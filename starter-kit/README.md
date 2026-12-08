# pulse

The weekly customer-pulse report for Fernhill Cafés, and the practice project for the course's assignments on issues and pull requests.

*Fernhill Cafés, its people, its customers and every survey answer in `data/` are invented for teaching.*

## What it does

Every week Fernhill's cafés export the answers to one survey question: "How likely is it that you would recommend Fernhill to a friend or colleague? (0 to 10)". `pulse` turns a week's answers into a Net Promoter Score for the whole chain and for each café:

```
python -m pulse data/2026-w48.csv
```

The rules for the score are in the docstring at the top of `pulse/metrics.py`.

## Set up once

You need Python 3.10 or later, git and the GitHub CLI. The course's setup page covers installing them. Then, from this folder:

```
python3 -m venv .venv               # on Windows: python -m venv .venv
source .venv/bin/activate           # Git Bash on Windows: source .venv/Scripts/activate
python -m pip install -r requirements-dev.txt
python -m pytest
```

Activate the environment again (the `source` line) each time you open a new terminal. While it is active, `python` means the right Python on every system.

## Where things are

| Path | What it holds |
| --- | --- |
| `pulse/` | The code: `survey.py` reads the export, `metrics.py` scores it, `report.py` formats it, `__main__.py` is the command line. |
| `tests/` | The tests, run by `python -m pytest` and by GitHub Actions on every pull request. |
| `data/` | Two weeks of survey answers and the list of cafés. |
| `world/` | The company, and the messages its people have sent. Each message is a request to turn into an issue. |
| `.github/` | The CI workflow, the issue forms and the pull request template. |
| `CLAUDE.md` | How a coding agent should work in this repository. Read it: the same rules apply to you. |
| `assignments/` | The three assignments, each with its rubric. |
| `evals/` | Templates for assignment 3's eval table, trace notes and ticket comparison. |
| `tools/` | `check.py` checks your work before you hand it in; `open_agent_pr.py` belongs to assignment 2. |

## The assignments

1. `assignments/a1-issue-to-merge/`: from Kofi's message to a merged fix (about 90 minutes).
2. `assignments/a2-gates-and-review/`: required checks, a review of an agent's pull request, and a dependency map (about 3 hours).
3. `assignments/a3-agent-opens-the-prs/`: Claude Code with Matt Pocock's skills opens the pull requests, and you evaluate them (about 5 hours).
