# Notes

Working notes for whoever teaches from, or extends, this workspace. See `MISSION.md` for the why. Facts verified against sources live in `instructor/research/` (not published); decisions and conventions live here.

## Who the learners are

- Graduate students, mostly data scientists, in week one of an introductory course on agentic coding with Claude Code and Matt Pocock's skills. They do customer-focused work: someone asks for something, they and their agent build it.
- Uneven git backgrounds. Assume clone, commit and push at most. Some have never configured git.
- They have Claude Code on a Claude Pro plan and a GitHub account. Laptops: Windows and macOS.
- Later in the course they work with traces and evals of agent runs. This week gives them the two records those are built on: the issue (what was asked) and the pull request (what was done, with its evidence).

## Decisions taken with the instructor (7 December 2026)

- **Publish.** The public site is `acatlin/gt_issues` on GitHub Pages, deployed by Actions once CI is green, as for `scenario_design`.
- **Probe for real.** Two private throwaway repositories hold the real runs behind every transcript: `acatlin/gt-issues-probe-demo` (the instructor's demonstrations) and `acatlin/gt-issues-probe-student` (assignments 1 to 3, done as a student would). The instructor deletes them afterwards; the gh token cannot (`gh auth refresh -s delete_repo` first).
- **Matt Pocock's skills** appear in the last demonstration and in assignment 3 only. Assignments 1 and 2 use plain git and gh, so the mechanics come before the automation.
- **Standalone.** The sibling site GitHub Branches for Agentic Coding (https://acatlin.github.io/github-branches/) is linked as further reading. No shared repositories or examples with it or with the PR mastery course.

## Teaching decisions

- **One argument.** The issue is the spec, the pull request is the evidence, the checks are the first evaluation, and the history is the trace. Every lesson, the deck, the demonstrations and the assignments come back to it.
- **Green is necessary, not sufficient.** The assignment 2 "agent's pull request" passes CI and still fails the issue: a boundary off by one, a test edited to match a drive-by change, and a claim in the body that is not true. Students learn to judge a PR against the issue's acceptance criteria, which is what an eval does.
- **Separate problems.** The demonstrations use a new café with no responses (Dockside), a refactor that silently drops rows, and comment themes. The assignments use the promoter threshold bug, the date-range request, the small-sample request and the manager packs. Lesson examples and tutor practice use other invented domains. Watching one never gives away another.
- **One case, three assignments.** Fernhill Cafés and the `pulse` tool run through all three, and the dependency map a student draws by hand in assignment 2 is compared with what `/to-tickets` produces in assignment 3.
- **The site never uses the instructor's account name.** Transcripts on public pages have the account and repository replaced (`YOUR-NAME/pulse`), and say so. Instructor pages keep the real names.

## Conventions

- Same design system as `scenario_design` and `pm_designthinking`: `assets/css/course.css`, with this course's block at the end (stage colours: issue, branch, pr, checks, merge). No inline `<style>` and no `style=""`.
- Interactive pieces are TypeScript in `src/`, bundled to `assets/js/course.js`. Storage keys start `gti:`.
- British spelling in running text; GitHub's own UI labels keep GitHub's spelling.
- Commands are shown for Git Bash, macOS and Linux; PowerShell differences only where they bite.
- Glossary terms (`reference/glossary.html`) are used with one meaning everywhere.
- Lessons: `lessons/000N-dash-case.html`, 4 to 6 of them (a test enforces the count). Demonstrations: `demos/000N-dash-case.html`.

## The build plan (7 December 2026)

Public site: `index.html` (plan for before, during and after class), `setup.html` (install and configure git and gh, create and clone a repository), six lessons, five demonstration pages, `assignments.html` (three assignments with rubrics), `tutor.html` (tutoring prompts per concept), `resources.html`, `reference/glossary.html`, `reference/cheat-sheet.html`, and the kit download.

Lessons: 1 the loop and git in ten minutes; 2 issues an agent can execute; 3 pull requests; 4 CI/CD; 5 dependency diagrams; 6 when the agent opens the pull request (traces and evals).

Demonstrations: 1 create, clone, push; 2 a customer message becomes an issue; 3 issue to merged pull request; 4 CI goes red, the check is made required, then the fix goes green; 5 the agent takes a ticket (`/to-tickets`, dependency diagram, Claude Code opens a PR, `/mattpocock-skills:code-review`, the trace, an eval table).

Assignments: A1 issue to merge (about 90 minutes); A2 gates, review and a dependency map (about 3 hours); A3 the agent opens the pull requests (about 5 hours).

Instructor (`instructor/`, ignored by git): deck and its build script, demonstration scripts with fallbacks, worked solutions with real transcripts, checkers' notes, research.

## Decisions taken during the build (7 December 2026)

- **The outcome is the pull request as the session left it.** Anthropic defines the outcome as "the final state in the environment at the end of the trial"; a trial is one session, and it ends with the pull request. The checks and reviews grade that outcome, and the merge is the reader's verdict on it. Lesson 6, the glossary, the tutor and the deck all say so.
- **Authors review in comments.** When Claude Code opens a pull request with the student's `gh` login, the student is its author: GitHub says authors cannot approve, and no GitHub page promises them Request changes (other projects report a 422). Worked answers tell students to send their verdict as a comment; the rules they set are the gate.
- **Loops in dependencies.** Tested in the student practice repository: GitHub refused an issue blocked by itself and a loop between two issues, and accepted a loop through three (`instructor/demo/transcripts/a2-cycle.txt`). The documentation is silent, so lesson 5 calls it observed, not documented, and tells students to check their own diagrams.
- **Rulesets on the private practice repositories.** The account's plan enforces them there: demonstration 4's pull request went from `UNSTABLE` to `BLOCKED` when the ruleset was added, and in assignment 2 a direct push to `main` was refused with "Changes must be made through a pull request." On GitHub Free a ruleset is enforced only on a public repository, so students' repositories are public.
- **Auto memory is off in the kit.** Claude Code's auto memory is on by default, and the start of `MEMORY.md` loads into every later session in the same repository. In the recordings, the setup session saved a note about what the user had accepted, which the next session would have read. Assignment 3 needs one independent session per ticket, so the kit ships `.claude/settings.json` with `"autoMemoryEnabled": false`, and the assignment says why.
- **`check.py` and the network.** A `gh` call that failed with a TLS timeout once turned into a false "0 issues have 'blocked by' links". The checker now retries a network failure twice and then stops with "could not reach GitHub". `gh auth status` calls the token invalid when it is offline, so the checker asks GitHub directly before it tells a student to sign in again.
- **How demonstration 5 and assignment 3 were recorded.** Claude Code ran headless (`claude -p`, then `--resume` for each answer), with the plugin pinned as students install it, the instructor's personal `CLAUDE.md` and connectors left out, auto memory off, and `gh pr merge` denied to the agent. Without a terminal there is no prompt to approve reading the skill's templates in the plugin folder, so that folder was passed with `--add-dir`. The clones lived outside the temporary folder, because Claude Code did not load a repository's `CLAUDE.md` from inside it.
- **One invented domain per page.** Lessons: community radio and a choir (1), a bus company and a leisure centre (2), a running club (3), an air-quality group (4), a tool library and a language school (5), an allotment society (6). Tutor: a community kitchen, Tidewater Ferries, the Northfield Junior Football League and the Saltworks Museum. No two pages share a fault, either.
- **The deck** is `instructor/deck/build-deck.cjs` (29 slides, notes timed to the minute; run of show in `instructor/deck/outline.md`). Rebuild with `node build-deck.cjs`; render with `tools/render-pptx.ps1` to check the layout.
