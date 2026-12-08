# Assignment 2: gates, a review and a map

*Fernhill Cafés and everyone in it are invented for teaching.*

Three of Noor's requests are waiting in `world/inbox/`. Before an agent works through requests like these for you, you need three things in place. You need gates that stop a broken change reaching `main`. You need the habit of judging a pull request against its issue rather than its green ticks. And you need a way to split a large request into issues an agent can take one at a time.

**By the end you can** make checks a required gate, review a pull request against its issue's acceptance criteria and back each finding with evidence, and split a request into issues whose dependencies you can draw.

**Time:** about 3 hours, in four parts that can be done on different days. **Work alone.** Assignment 1 must be merged first. As in assignment 1, type the git and gh commands yourself.

**Hand in:** the URL of your `pulse` repository, and the output of `python tools/check.py a2`.

## Part 1. Make the checks a gate (40 minutes)

Right now the `tests` check runs on every pull request, but nothing stops you merging when it is red, or pushing straight to `main`.

1. **Issue.** Open a **Change request**. CI should also run the report on real data, but only after the tests pass. Acceptance criteria: a `report` job runs `python -m pulse data/2026-w48.csv`; it waits for `tests` and is skipped if the tests fail; both appear as checks on pull requests.
2. **Branch and change.** Cut a branch for the issue. In `.github/workflows/tests.yml`, add a second job under `jobs:` at the same indentation as `tests:`:

   ```yaml
     report:
       name: report
       needs: tests
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v7
         - uses: actions/setup-python@v7
           with:
             python-version: "3.12"
         - name: Run the weekly report
           run: python -m pulse data/2026-w48.csv
   ```

   `needs: tests` is a dependency: `report` starts only when `tests` has succeeded. In the pull request, explain in one sentence why the report should wait for the tests.
3. **Pull request.** Open it, watch both checks, then open the run on GitHub (**Actions** tab, or **Details** next to a check). The run's summary page draws the two jobs as a graph, `tests` then `report`. Merge when both are green.
4. **Ruleset.** On GitHub, open **Settings**, then **Rules → Rulesets**, then **New ruleset → New branch ruleset**.
   - Name it `main`. Set **Enforcement status** to **Active**.
   - Under **Target branches**, choose **Add target → Include default branch**.
   - Leave **Restrict deletions** and **Block force pushes** ticked.
   - Tick **Require a pull request before merging**, and leave the required approvals at 0. GitHub never lets you approve your own pull request, so requiring an approval would lock you out of your own repository.
   - Tick **Require status checks to pass**. Add the checks `tests` and `report`. A check appears in the search only after it has run at least once.
   - Click **Create**.
5. **Prove that it works.** Try to push a commit straight to `main`:

   ```
   git switch main
   git pull
   git switch -c try-main
   git commit --allow-empty -m "Try to push straight to main"
   git push origin try-main:main
   ```

   GitHub refuses the push and names the rules it broke. Paste the refusal into a comment on your Part 1 issue: it is your evidence that the gate works. Then tidy up with `git switch main` and `git branch -D try-main`.

## Part 2. Review the agent's pull request (60 minutes)

A practice agent is going to take Noor's request about small cafés (`world/inbox/03-noor-small-cafes.md`) and open a pull request for it. Its change passes every check, and you decide whether it is done.

1. Start it from an up-to-date `main`:

   ```
   git switch main
   git pull
   python tools/open_agent_pr.py
   ```

   The script files an issue for Noor's request, written as a teammate would write it, and then acts as the agent. It works on a branch, opens a pull request that closes the issue, and prints both links. The pull request is opened under your account, because the script uses your login.
2. **Review it against the issue, not against the checks.** Read the issue's acceptance criteria first. Then for each criterion, find what in the change meets it and decide how you would know. Run it yourself:

   ```
   gh pr checkout <number>
   python -m pytest
   python -m pulse data/2026-w48.csv
   ```

   Read every test that changed, not only the new ones. Check each claim in the pull request's body, and each ticked box. There are at least three problems, and none of them turns a check red.
3. **Write the review.** On the **Files changed** tab, leave a comment on each line you are worried about, then click **Submit review** and choose **Comment**. You can also run `gh pr review <number> --comment --body-file review.md`. GitHub won't let the author of a pull request approve it. The script opened this one under your account, so you can only comment, but on a team someone else would be the reviewer. Each finding names the criterion or rule it breaks, gives the evidence (a line, or a command and what it printed), and says what would fix it.
4. **Fix it on the same branch.** Here you are the human in the loop. For each finding, write a failing test first where a test can show it, then fix it. Undo anything the issue did not ask for. Rewrite the pull request's body so every claim and every tick is true (`gh pr edit <number> --body-file body.md`). Push, wait for both checks, and merge.

## Part 3. Noor's week (40 minutes)

Noor's message in `world/inbox/02-noor-which-week.md` asks for the report to say which dates it covers.

1. Write the **Change request** yourself. Think about the cases a quick reading misses. What if nobody answered on the Monday? What if the week runs across the end of a month, or of a year? Write criteria that settle each case, and say how the dates should look.
2. Take it through the gate: branch, failing tests first, change, pull request with evidence, both checks green, merge.

## Part 4. Map the manager packs (40 minutes)

Noor's last message, `world/inbox/04-noor-manager-packs.md`, is too big for one pull request. **Don't build it.** Plan it.

1. Split it into four to seven issues. Each one should be a thin slice that Noor could see working on its own, from reading the data to a file she can open: a *tracer bullet*. Avoid one issue per layer ("the data", "the formatting"), because no layer works on its own. Each issue gets its own acceptance criteria.
2. Draw the order as a dependency diagram, in Mermaid. An arrow `A --> B` means B needs A first, that is, A blocks B:

   ````
   ```mermaid
   flowchart LR
     A[One pack for one café] --> B[Packs for every café]
     A --> C[Up or down since last week]
   ```
   ````

3. Create a parent issue called **Manager packs** that holds Noor's request and the diagram (GitHub draws Mermaid in issues). Then create each slice as a sub-issue, and record each arrow as a blocking link:

   ```
   gh issue create --title "..." --body-file slice.md --parent <parent> --blocked-by <number>
   gh issue view <parent> --json subIssues
   ```

   The arrows in your diagram and the "blocked by" links on GitHub must match.
4. Keep the parent and its sub-issues open. In assignment 3 an agent proposes its own split of the same request, and you compare the two.

## Part 5. Check (5 minutes)

```
python tools/check.py a2
```

Fix every `[FAIL]`.
