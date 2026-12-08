# Rubric: assignment 1

100 points. Each criterion is marked at one of four levels: exemplary (all the points), proficient (about three quarters), developing (about half), missing (none).

| Criterion | Points | What earns the points |
| --- | --- | --- |
| **The issue** | 30 | Uses the Bug report form, with every field filled. The title says what is wrong. The evidence (the report line, Kofi's words, the definition) is quoted, not paraphrased. The acceptance criteria can each be checked by running something, and they cover the boundary score and the report as a whole. "Out of scope" names something real. Someone outside the conversation could act on it. |
| **Test first** | 15 | A test for a score of 9 is added before the fix, and the pull request shows it failing and then passing. No existing test's expected value is changed. |
| **Branch and commits** | 10 | The branch is cut from an up-to-date `main` and named `<issue-number>-<slug>`. The commit message says what changed. The diff contains nothing the issue did not ask for. |
| **The pull request** | 25 | The body starts with a closing keyword for the issue. "How I checked" lists real commands and their output. Each acceptance criterion is ticked only where that evidence supports it. The checks are green before the merge. |
| **Merge and closure** | 10 | The pull request was squash-merged and its branch deleted. The issue closed itself as completed and shows the pull request under Development. Local `main` is up to date. |
| **The reply to Kofi** | 10 | It is written for Kofi, not for developers. It gives the corrected score for Harbour St and says what was wrong, in two or three sentences. |
