# Assignment 3: the agent opens the pull requests

*Fernhill Cafés and everyone in it are invented for teaching.*

Noor's manager packs (`world/inbox/04-noor-manager-packs.md`) are the biggest request in the inbox. In assignment 2 you split them into issues by hand. Now an agent splits the request, writes the code and opens the pull requests, and your job changes. You choose the tickets, review what comes back against them, merge, and keep score. The records you learned to read become the material of an evaluation. The issue is the task. The pull request and its checks are the outcome. The session transcript is the trace.

**By the end you can** direct a coding agent through issues and pull requests, review its pull requests against their acceptance criteria with a two-axis review, record the results in an eval table, and read a session transcript as a trace that you can compare with what the agent claimed.

**Time:** about 5 hours, over two or three sittings. If you reach your Claude plan's usage limit, stop and come back later: the work lives in GitHub, not in the session. **Work alone.** In this assignment the agent may run git and gh for you, but only you merge.

**Hand in:** the URL of your `pulse` repository, and the output of `python tools/check.py a3`.

## Before you start

- Assignment 2 is merged, the ruleset on `main` is active, and your manager-packs parent issue and its sub-issues are still open.
- Matt Pocock's skills are installed, as the setup page describes: `claude plugin install mattpocock-skills@claude-plugins-official`. With the plugin, every skill starts `/mattpocock-skills:`. Plain `/code-review` is Claude Code's own built-in reviewer, a different tool. If you installed the skills as files with `npx skills` instead, leave out the prefix.
- Start every session from the top folder of your repository, on an up-to-date `main`: `git switch main`, `git pull`, then `claude`.
- When Claude Code asks for permission to run a command, read the command before you allow it.
- Leave Claude Code's auto memory off in this repository. Auto memory is on by default, and the notes Claude saves for itself load at the start of every later session in the same repository ([Claude Code docs, memory](https://code.claude.com/docs/en/memory)). One ticket's session could then start with notes from another, and the trials would no longer be independent. The kit's `.claude/settings.json` turns it off with `"autoMemoryEnabled": false`.

## Part 1. Configure the skills for this repository (20 minutes)

1. Open a **Change request**: configure Matt Pocock's engineering skills for this repository. Acceptance criteria: `docs/agents/` records GitHub issues as the tracker and the triage labels; the labels exist on GitHub; `CLAUDE.md` gains the skills' section.
2. Cut its branch, then start `claude` and run `/mattpocock-skills:setup-matt-pocock-skills`. When it asks, choose GitHub issues as the tracker, accept the default triage labels, and choose a single domain context. Read every file it writes.
3. Check the labels with `gh label list`. If `ready-for-agent` is missing, create it, because the ticket skill applies it:

   ```
   gh label create ready-for-agent --description "Fully specified, ready for an AFK agent"
   ```

4. Commit with `Refs #<number>`, open the pull request and merge it. Even configuration goes through the gate.

## Part 2. Let the agent split the request (30 minutes)

1. Start a fresh session on `main`. You want a split made independently of yours from assignment 2, so the agent must not read your manager-packs issues, this assignment or `evals/`. Not mentioning them is not enough: with `gh`, the agent can list every issue in the repository. When this assignment was tested, it read the assignment 2 split in its first minutes. So fence them off in your first message, and turn down any command that would read them.
2. Your first message:

   ```
   Read world/company.md and world/inbox/04-noor-manager-packs.md, then ask me about anything the request leaves open. I'm Noor's analyst. Don't read the repository's existing issues, the assignments/ folder or evals/: I want your split, made independently.
   ```

   Answer its questions as Noor's analyst would. Then run `/mattpocock-skills:to-tickets`.
3. It proposes tickets, each a tracer bullet with its blocking edges, and asks you to check the breakdown before it publishes. Push back on any ticket that is a layer rather than a slice, or that has criteria nobody could check. When you are satisfied, let it publish the tickets as GitHub issues with native "blocked by" links.
4. Look at what it made: `gh issue list --label ready-for-agent`. Open each issue and its **Relationships**.
5. Copy `evals/ticket-comparison.md` from the kit's template (it is already in `evals/`) and fill it in. Draw the agent's dependency diagram in Mermaid beside yours from assignment 2. Note where the two splits agree, where they differ and which is better for an agent to work from. First look back over the commands the session ran: if it read your assignment 2 issues anyway, say so in the comparison, because the two splits are then not independent.
6. Choose one set to build, and close the other set as not planned, linking the set you chose:

   ```
   gh issue close <number> --reason "not planned" --comment "Superseded by #<number>"
   ```

## Part 3. The agent takes the tickets (about 2 hours)

For at least three tickets, in dependency order (start with those nothing blocks):

1. `git switch main`, `git pull`, then start a **new** session with `claude`. Use one session per ticket, so the agent starts each ticket with only the ticket and `CLAUDE.md` in mind.
2. Type only: `Work on issue #<number>. Follow CLAUDE.md.` If the ticket and `CLAUDE.md` are not enough, that is a finding for your eval table. Don't fix it by typing more instructions.
3. Don't help unless it asks. When it reports a pull request, note the number, how long the session took and whether you had to step in.
4. Before you leave the session, export its transcript for Part 6: `/export evals/traces/issue-<number>.txt`. The kit's `.gitignore` keeps `evals/traces/` out of git, because transcripts contain paths and details from your machine.

The ruleset requires each branch to be up to date with `main` before it merges. After you merge one pull request, the others show that their branch is out of date. Click **Update branch** on GitHub, or run `gh pr update-branch <number>`, then wait for the checks again.

## Part 4. Review each pull request (about 1 hour)

For each pull request the agent opened:

1. **Checks.** Run `gh pr checks <number>`. Green is necessary, not sufficient.
2. **Two-axis review.** Run `gh pr checkout <number>`, start a fresh session, and run `/mattpocock-skills:code-review main`. It reviews the change since `main` on two axes. **Standards** asks whether the code follows the repository's rules. **Spec** asks whether it does what the ticket asked, and only that. The Spec reviewer finds the ticket through the `Refs #<number>` lines in the commit messages.
3. **Your own review.** Do it as in assignment 2. Check each acceptance criterion against evidence. Run the tests and the report, read every changed test, and check each claim in the body.
4. **Verdict.** There are three possible outcomes:
   - You merge it.
   - You post your findings as a comment, then in a new session ask the agent: `Address the review on pull request #<number>.` After that you review again.
   - You close it and explain why on the ticket.

## Part 5. Keep score (30 minutes)

Fill in `evals/eval-table.md`, one row per pull request, then the summary under the table. A row needs evidence for each judgement: a link, a line or a command's output.

## Part 6. Read one trace (30 minutes)

Choose one implementation session from Part 3 and open its exported transcript. If you forgot to export it, run `claude --from-pr <number>`, choose the session, and run `/export` in it. Then fill in `evals/trace-notes.md`. Set out what the agent read, ran, changed and asked, in order. Note where it made a decision the ticket did not settle. Then compare the commands it actually ran with what its pull request says it checked.

## Part 7. Improve the harness (20 minutes)

From your eval table, choose the failure that cost you the most. Make one change that should prevent it next time, in `CLAUDE.md` or in an issue form. Put it through an issue and a pull request, and use the row of the eval table as the "Why".

## Part 8. Hand in

Commit `evals/` through an issue and a pull request, then run:

```
python tools/check.py a3
```

Fix every `[FAIL]`.
