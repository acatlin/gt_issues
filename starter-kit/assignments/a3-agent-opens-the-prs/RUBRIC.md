# Rubric: assignment 3

100 points. Each criterion is marked at one of four levels: exemplary (all the points), proficient (about three quarters), developing (about half), missing (none).

| Criterion | Points | What earns the points |
| --- | --- | --- |
| **Skills configured through the gate** | 5 | The skills' setup arrives through its own issue and pull request. `docs/agents/` exists and the triage labels exist on GitHub. |
| **Tickets and the comparison** | 15 | The agent's split is published as issues with native blocking links. The comparison draws both dependency diagrams, names where they agree and differ, says which is better for an agent and why, and the set not built is closed as not planned with a link. |
| **Agent pull requests** | 15 | At least three tickets, each worked in its own session, in dependency order. Each pull request was opened by the agent, starts with a closing keyword for its ticket, and has commits that reference the ticket. |
| **Reviews and verdicts** | 25 | Every pull request has the two-axis review and your own review against its criteria, with evidence. At least one verdict disagrees with the checks or with the automated review, and says why. Changes are requested where the agent fell short, and are followed up. |
| **The eval table** | 20 | One row per pull request, each judgement backed by evidence. The summary gives counts and the first-submission pass rate, names the most common failure and what allowed it, and says where you overruled the checks or the review. |
| **The trace** | 15 | One session is laid out step by step from its transcript. The notes find the decisions the ticket did not settle, and compare what the agent ran with what its pull request claimed. |
| **One change to the harness** | 5 | One change to `CLAUDE.md` or an issue form, justified by a row of the eval table, merged through an issue and a pull request. |
