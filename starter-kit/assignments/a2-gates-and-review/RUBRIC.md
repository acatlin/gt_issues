# Rubric: assignment 2

100 points. Each criterion is marked at one of four levels: exemplary (all the points), proficient (about three quarters), developing (about half), missing (none).

| Criterion | Points | What earns the points |
| --- | --- | --- |
| **A job that needs another** | 10 | A `report` job with `needs: tests` was added through its own issue and pull request. Both checks were green before the merge. The pull request explains in one sentence why the report waits for the tests. |
| **The gate, proven** | 15 | An active ruleset on the default branch requires a pull request (0 approvals) and the `tests` and `report` checks, and blocks force pushes and deletion. The refusal of a direct push to `main` is pasted into the Part 1 issue as evidence. |
| **Review of the agent's pull request** | 30 | The review finds the boundary at 30 that is off by one, the change outside the issue that came with an edited test, and the claims in the body and the ticked boxes that are not true. Each finding names the criterion or rule it breaks, gives evidence (a line, or a command and its output) and says what would fix it. |
| **Fixed and merged through the gate** | 10 | On the agent's branch, a test at exactly 30 fails first and then passes, the change outside the issue and the edited expected values are undone, and the body is rewritten so every claim is true. The pull request is merged with both checks green. |
| **Noor's week, issue to merge** | 15 | The change request's criteria settle a week with no Monday responses and a week that crosses a month or a year, and say how the dates should look. There is a test for each criterion, the pull request carries its evidence, and it is merged through the gate. |
| **Dependency map** | 20 | Four to seven issues, each a slice Noor could see working, each with its own acceptance criteria. A parent issue holds the Mermaid diagram. Sub-issues and "blocked by" links on GitHub match the diagram's arrows exactly, with no cycles. |
