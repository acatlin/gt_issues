# Issues and Pull Requests for Agentic Work

A week-one module for graduate students who build for customers with coding agents: git, GitHub issues, branches, pull requests, CI checks and dependency diagrams, taught as the records they will later use to evaluate an agent's work. It has six short lessons, five demonstrations, three assignments of rising difficulty on one case, tutoring prompts, and an annotated list of sources.

**The site:** https://acatlin.github.io/gt_issues/

The module's argument, in one line: the issue is the spec, the pull request is the evidence, the checks are the first evaluation, and the history is the trace.

## What is here

| Path | What it is |
| --- | --- |
| `index.html` | Home page: the plan for before, during and after class |
| `setup.html` | Install and configure git and the GitHub CLI, then create, clone and push to a practice repository |
| `lessons/` | Six lessons: the loop; issues an agent can act on; pull requests; checks; dependency diagrams; when the agent opens the pull request. Each states its win, cites its sources and ends with a quiz |
| `demos/` | Five demonstrations, each with its steps and a recorded run: create, clone, push; a customer's message becomes an issue; from issue to merged pull request; red, then required, then green; the agent takes a ticket |
| `assignments.html` | Three assignments on one invented case, with their rubrics |
| `starter-kit/` | `pulse`, a small Python tool for an invented café chain, with its CI workflow, issue forms, pull request template, checkers and the three assignments. Students download it as `pulse-kit.zip` from the assignments page |
| `tutor.html` | Prompts that turn an AI assistant into a tutor for one concept at a time |
| `resources.html` | The sources behind the module, with a note on how far to trust each |
| `reference/` | A glossary and a one-page cheat sheet |
| `assets/`, `src/` | One shared stylesheet, and the TypeScript behind the quizzes, exercises and prompt builders |
| `MISSION.md`, `RESOURCES.md`, `NOTES.md`, `learning-records/` | The teaching workspace: why the module exists, its sources, and the decisions behind it |

Worked solutions, the lecture deck and the demonstration scripts are not in this repository.

## For students

Start at the site's setup page. It takes you from installing git to a public repository called `pulse` with the practice kit in it and a green check; all three assignments happen in that repository. It is public because, on a free GitHub account, rulesets and required fields on issue forms work only in public repositories. Everything in the kit is invented, so nothing private is exposed.

The kit needs Python 3.10 or later, git and the GitHub CLI. Assignment 3 also needs Claude Code and Matt Pocock's skills, which the setup page installs.

## Building and testing

Needs Node 24 or later. The kit's tests also need Python 3.10 or later with pytest (`python -m pip install -r starter-kit/requirements-dev.txt`); set `PYTHON` to use a particular interpreter.

```sh
npm ci
npm run check        # type-check, build, unit and content tests, HTML validation, internal links
npm run serve        # the built site at http://localhost:4173
npm run check:links  # every external link (slow; also runs weekly in Actions)
```

The pages are plain HTML and also open straight from disk once `npm run build` has produced `assets/js/course.js`.

What the tests hold in place:

- there are six lessons and five demonstrations, numbered in order;
- every lesson states its win, cites its sources, recommends a primary source, points to the tutor, ends with a quiz of at least four questions, and uses an invented example of its own rather than the assignments' case;
- every quiz question's options have the same number of words and nearly the same length, so that formatting gives nothing away;
- no page shows a real account, email address, home folder or private repository: recorded runs say `YOUR-NAME` and `C:\Users\you`;
- the kit ships its three assignments with rubrics worth 100 points and nothing from the instructor's folder, and passes its own tests with the planted bug still in place;
- every internal link and anchor resolves.

GitHub Actions runs the same checks on each pull request and publishes the site from `main` to GitHub Pages once they pass.

## Adding a lesson

`NOTES.md` has the conventions and the examples reserved for the demonstrations and the assignments. Copy `lessons/0001-the-loop.html` as the pattern, and update the lesson count in `tests/content.test.ts`.

## Sources

Commands and claims are checked against official documentation (git, GitHub, Claude Code and Anthropic), and the demonstrations' transcripts come from real runs in practice repositories, with the account and repository names replaced. Every source is listed on the [resources page](https://acatlin.github.io/gt_issues/resources.html). For more on branches, see [GitHub Branches for Agentic Coding](https://acatlin.github.io/github-branches/).

Fernhill Cafés, its people and its survey data are invented, as are the organisations in the lessons' examples, and each page says so.

## Reuse

No open licence has been applied yet. Until one is, please link to the site rather than copying it. Quoted material belongs to its authors, and the fonts in `assets/fonts/` come with their own licences.
