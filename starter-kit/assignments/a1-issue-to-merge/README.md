# Assignment 1: from a customer's message to a merged fix

*Fernhill Cafés and everyone in it are invented for teaching.*

Kofi runs the Harbour St café, and he thinks the weekly report is wrong about it. You will turn his message into an issue that someone outside the conversation could act on, fix the problem test-first on a branch, and merge the fix through a pull request that carries its own evidence. From assignment 3 onwards, an agent works through this same loop for you, so learn it by hand first.

**By the end you can** write a bug issue with acceptance criteria that can be checked, and take it to a merged pull request that closes it and shows how it was checked.

**Time:** about 90 minutes, once the setup page is done. **Work alone.** Type the git and gh commands yourself. You may ask Claude Code, or a tutor prompt from the course site, to explain anything, but don't let it run the commands for you in this assignment.

**Hand in:** the URL of your `pulse` repository, and the output of `python tools/check.py a1`.

## Before you start

Follow the course's setup page. By the end of it you have git and the GitHub CLI (`gh`) installed and signed in, and a **public** repository called `pulse` with the kit in it. Its `tests` check should be green on the Actions tab. The repository must be public: on a free GitHub account, rulesets and required fields on issue forms only work in public repositories. Everything in the kit is invented, so nothing private gets published.

All commands below run from the top folder of your repository.

## Steps

### 1. Read and reproduce (10 minutes)

1. Read `world/company.md`, then Kofi's message in `world/inbox/01-kofi-our-score.md`.
2. Run the report and find Harbour St's line:

   ```
   python -m pulse data/2026-w48.csv
   ```

3. Read the docstring at the top of `pulse/metrics.py`. It is the definition of the score. Find the line of code that disagrees with it. **Don't fix it yet.**

### 2. Write the issue (20 minutes)

On GitHub, open **Issues → New issue → Bug report** and fill in every field.

- **Title.** Say what is wrong, not how to fix it.
- **What happened.** Include the report line and what Kofi said.
- **What should happen.** Quote the definition.
- **Steps to reproduce.** Write them so a stranger gets the same result.
- **Acceptance criteria.** Three to five checkboxes. Each must be checkable by running something. Include one about the boundary score and one about the report as a whole.
- **Out of scope.** Name what the fix must not change.
- **Who reported it.** Kofi, and when.

Before you submit, ask one question: could a teammate who wasn't in the room, or a coding agent, fix it from this issue alone, and know when they had finished? If not, add what is missing.

Note the issue's number. The steps below assume it is `#1`.

### 3. Branch (5 minutes)

```
git switch main
git pull
git switch -c 1-nine-is-a-promoter
```

The branch name starts with the issue's number, so anyone can trace the branch back to the issue.

### 4. Test first, then fix (15 minutes)

1. In `tests/test_metrics.py`, add a test that says a score of 9 is a promoter.
2. Run `python -m pytest`. Your new test should fail, and the failure message should say why. Copy the failure: it is evidence for your pull request.
3. Fix the one line in `pulse/metrics.py`.
4. Run `python -m pytest` again; everything should pass. Then run the report again and compare Harbour St's line with step 1.

### 5. Commit and push (5 minutes)

```
git status
git diff
git add pulse/metrics.py tests/test_metrics.py
git commit -m "Count a score of 9 as a promoter" -m "Refs #1"
git push -u origin 1-nine-is-a-promoter
```

Read `git diff` before you commit. Only the change the issue asked for should be in it. The second `-m` adds a line that points the commit at its issue: the history then leads back to the request.

### 6. Open the pull request (15 minutes)

Run `gh pr create` and answer its questions, or use the **Compare & pull request** button on GitHub. The body starts from the kit's template. Fill it in as follows:

- **`Closes #1`** (use your issue's number). This keyword links the pull request to the issue and closes the issue when the PR is merged. It only works because the pull request targets `main`, the default branch.
- **What changed** and **Why**, in a sentence each.
- **How I checked.** List the commands and what they printed: the failing test before the fix, the passing run after it, and the report line before and after.
- **Acceptance criteria.** Copy them from the issue. Tick each one only if the evidence above shows it.

Then watch the checks:

```
gh pr checks --watch
```

Open the pull request's **Files changed** tab and read the diff as a reviewer would. Does it do what the issue asked, and nothing more?

### 7. Merge and close the loop (10 minutes)

Merge with **Squash and merge** on GitHub, or run:

```
gh pr merge --squash --delete-branch
```

Then look at what the merge did:

```
gh issue view 1
git switch main
git pull
git log --oneline -3
```

The issue should now be closed, with your pull request listed under **Development**. Finish with a comment on the issue: a reply to Kofi in two or three sentences he would understand. Say what was wrong, give the corrected score for his café, and say whether he needs to do anything.

### 8. Check (5 minutes)

```
python tools/check.py a1
```

Fix every `[FAIL]`. A `[WARN]` is worth reading but doesn't stop you handing in.
