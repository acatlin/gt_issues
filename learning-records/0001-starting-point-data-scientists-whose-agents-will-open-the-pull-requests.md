# Starting point: data scientists whose agents will open the pull requests

The learners are graduate data science students in week one of an introductory course on agentic coding with Claude Code and Matt Pocock's skills. By the instructor's account they do customer-focused work, their git backgrounds are uneven (clone, commit and push at most; some have never configured git), and within weeks their agent will write the code and open the pull requests, with traces and evals to follow. So issues and pull requests are taught as the records an agent's work is judged against, not as project administration.

## Implications

- Teach the mechanics only as far as the records need them: git as four places and a branch per issue, GitHub as issues, pull requests, checks and rules. Rebase, forks and Projects stay out (see `MISSION.md`).
- Lean on what data scientists already know: an issue is a task with success criteria, a pull request an outcome with a claimed evaluation attached, a merged history a labelled dataset. SWE-bench, built from exactly these records, is the bridge; its Verified subset shows the two faults students must avoid (38.3% of tasks underspecified, 61.1% with unfair tests).
- Expect the reflex to stop at green. Every lesson, demonstration and assignment returns to judging the pull request against the issue's acceptance criteria, with "not verified" as an honest grade.
- When an agent opens the pull request with the student's own `gh` login, the student is its author: they cannot approve it, and GitHub does not promise them Request changes. Reviews are written as comments, and the gate is the rules they set.
- No evidence of learning yet. The next records should come from the lab and the three assignments: whose acceptance criteria can be run, who ticks a criterion without evidence, and who notices the agent's pull request in assignment 2 is green and still wrong.
