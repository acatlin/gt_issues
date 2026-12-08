# Issues and Pull Requests for Agentic Work: Resources

The curated sources for this course. Lessons, demonstrations and the deck draw their claims from here and from the verified fact sheets in `instructor/research/`, not from memory. The public version, with a note on every entry, is `resources.html`; this file is the working list for whoever extends the course. Every page was opened and read in the first week of December 2026.

## Knowledge

### If you only have an hour

- [GitHub Docs, About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues)
  What an issue is for, in GitHub's words: “to plan, discuss, and track work”. Short, and it links to everything else an issue can carry: forms, labels, sub-issues, dependencies. Lesson 2 adds what GitHub leaves out: how to write one that someone else can act on. (Docs GitHub · free · vendor documentation)
- [GitHub Docs, Pull requests](https://docs.github.com/en/pull-requests/reference/pull-requests)
  A one-page tour of a pull request: the five tabs (Conversation, Commits, Checks, Files changed and the rest) and the merge box that says what still blocks merging. Read it with a real pull request open in the next tab. (Docs GitHub · free · vendor documentation)
- [GitHub Docs, Linking a pull request to an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)
  The closing keywords, Closes, Fixes and Resolves with their variants, and the rule that catches people out: they work only when the pull request targets the default branch. This link between the request and the change is what every later eval of an agent relies on. (Docs GitHub · free · vendor documentation)
- [Martin Fowler, Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html)
  The long essay that defined the practice for most of the industry: integrate at least daily, and verify every integration with an automated build that includes the tests. Read the opening and the section on the practices; skim the rest. Lesson 4 sets GitHub's narrower use of the word beside his. (Reading martinfowler.com, revised over many years · free · an experienced practitioner's essay; argument from practice, not data)
- [Matt Pocock, Tracer bullets](https://www.aihero.dev/tracer-bullets)
  Why an agent should build a thin slice that works end to end before it builds any layer in full, with the idea traced to The Pragmatic Programmer. Short, practical, and the reasoning behind the ticket skill in assignment 3. (Reading AI Hero, 22 January 2026 · free · a teacher who sells courses on the same tools; experienced opinion)
- [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
  The vocabulary this module uses for grading agents: task, trial, grader, transcript, outcome and harness, and the difference between pass@k and pass^k. Written for teams building agents, but the first half is the clearest short account of what an eval is. Lesson 6 maps each term onto an issue and a pull request. (Reading Anthropic · free · a model maker writing about evaluating its own kind of product; practitioner guidance)

### Git

- [Scott Chacon and Ben Straub, Pro Git, section 1.3: What is Git?](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F)
  Snapshots, not differences, and the three states a file can be in: modified, staged, committed. Ten minutes that make every later command make sense. The whole book is free, and sections 2.2, 2.5 and 3.1 cover recording changes, remotes and branches. (Book git-scm.com, second edition · free · by a co-founder of GitHub and a colleague; a few commands shown are now called deprecated modes, and still work)
- [git reference: git-switch, git-pull and git-log](https://git-scm.com/docs/git-log)
  The manual pages for the commands this module uses most. Terse, exact, and current with each release. The git-pull page explains why git pull now refuses to merge by default when your branch and the remote's have both moved on. (Docs git project · free · the reference itself)
- [GitHub CLI manual](https://cli.github.com/manual/gh_run_view)
  Every gh command with its flags and examples. Start at gh run view for reading a failed check's log, then use the index for gh issue, gh pr and gh repo. Adding --help to any command, as in gh pr create --help, gives the same text offline. (Docs GitHub · free · vendor documentation)

### Issues

- [GitHub Docs, Syntax for issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms)
  How the kit's Bug report and Change request forms are built: a YAML file per form, a field per question, and required for the ones that matter. Required fields are enforced only in public repositories, one reason your pulse repository is public. Forms are in public preview. (Docs GitHub · free · vendor documentation)
- [GitHub Docs, Adding sub-issues and Creating issue dependencies](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies)
  The two relationships lesson 5 keeps apart: a sub-issue says what belongs to what, and "blocked by" says what must come first. Both pages give the web steps and the gh flags. (Docs GitHub · free · vendor documentation; dependencies are available on GitHub Free)
- [GitHub Docs, Managing labels](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels)
  The ten labels every new repository starts with, and how to add your own. Matt Pocock's skills add triage labels, such as ready-for-agent, on top of these. (Docs GitHub · free · vendor documentation)

### Pull requests and review

- [GitHub Docs, Creating a pull request](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request)
  The web and gh routes, base and compare branches, and drafts. Note that a pull request can only be opened between two different branches, which is why every change in this module starts with one. (Docs GitHub · free · vendor documentation)
- [GitHub Docs, Reviewing proposed changes in a pull request](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request)
  The three kinds of review, comments on single lines, and two facts the assignments depend on: authors cannot approve their own pull requests, and on its own "Request changes" is advice, not a block. (Docs GitHub · free · vendor documentation)
- [GitHub Docs, Pull request merges](https://docs.github.com/en/pull-requests/reference/pull-request-merges)
  Merge commits, squash and merge, rebase and merge, and what each does to the history. This module squash-merges, so that main has one commit per pull request. (Docs GitHub · free · vendor documentation)
- [GitHub Docs, About issue and pull request templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates)
  Where templates live and how GitHub finds them. The kit's pull request template is why every description in the assignments starts with Closes # and has a "How I checked" section. (Docs GitHub · free · vendor documentation)

### Checks, gates and CI/CD

- [GitHub Docs, Understanding GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions)
  Workflows, events, jobs, steps and runners, defined on one page. Read it before the workflow syntax reference, which is where needs, if and paths are specified. (Docs GitHub · free · vendor documentation)
- [GitHub Docs, Troubleshooting required status checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)
  The page to open when a pull request says a check is "Expected" and never arrives. It explains why a workflow skipped by a path filter blocks merging, why a skipped job counts as passing, and why checks from an earlier commit do not count. (Docs GitHub · free · vendor documentation)
- [GitHub Docs, About rulesets and Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)
  How a convention becomes a gate: require a pull request, require named checks, block force pushes. Rulesets are free on public repositories and need a paid plan on private ones, the other reason your practice repository is public. (Docs GitHub · free · vendor documentation)
- [Jez Humble, Continuous Delivery and Martin Fowler, ContinuousDelivery](https://martinfowler.com/bliki/ContinuousDelivery.html)
  The two short definitions that keep continuous delivery (always able to release) apart from continuous deployment (every passing change is released). GitHub's pages use "CD" for both, and lesson 4 explains why the difference matters. (Reading continuousdelivery.com and martinfowler.com (the bliki entry is from 2013) · free · Humble co-wrote the standard book on the subject; argument from practice)

### Slicing work and drawing dependencies

- [Matt Pocock, the to-tickets skill](https://github.com/mattpocock/skills/blob/b2fb441/skills/engineering/to-tickets/SKILL.md)
  The instructions the agent follows in assignment 3 when it splits a request into tickets: vertical slices, each declaring what blocks it, published as issues with native blocking links, worked from the frontier. Reading a skill is reading the harness: this is what the agent was told. (Code github.com/mattpocock/skills, as read in December 2026 · free · open source, by a teacher who sells courses on the same tools)
- [GitHub Docs, Creating diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
  How to write a Mermaid diagram that GitHub draws in an issue, a pull request or a Markdown file. Everything in the dependency map of assignment 2 starts here. (Docs GitHub · free · vendor documentation)

### Agents, traces and evals

- [Claude Code docs, Best practices](https://code.claude.com/docs/en/best-practices)
  The maker's advice on working with its coding agent. Two parts matter here: give the agent a way to verify its work, and ask for evidence rather than accepting “All tests pass” on trust. Both are the pull request habits of lesson 3, applied to an agent. (Docs Anthropic, updated often · free · vendor documentation for its own product)
- [Claude Code docs, Sessions and Monitoring](https://code.claude.com/docs/en/monitoring-usage)
  Where a session's transcript is kept, for how long, and how to resume or export one; and, for teams, how to send traces of each prompt and tool call to an OpenTelemetry collector. The transcript format is called internal, so read it, but don't build on it. (Docs Anthropic · free · vendor documentation; telemetry traces are in beta)
- [Carlos Jimenez and colleagues, SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770)
  The benchmark that turned issues and pull requests into an eval: 2,294 real issues from 12 Python projects, each graded by tests that must go from failing to passing while the rest keep passing. Read the introduction and the section on how tasks were built, and you will see the loop of this module as a dataset. (Paper ICLR 2024 · free on arXiv · peer-reviewed; academic authors)
- [OpenAI, Introducing SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/)
  Human reviewers re-read SWE-bench's tasks and found many underspecified or unfairly tested, then kept 500 that held up. The lesson for your own issues: a task is only as good as its description and its tests. (Reading OpenAI · free · a model maker improving a benchmark it reports on; the method is described in full)
- [Anthropic, Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
  An engineering account of getting an agent to work across many sessions: one feature at a time, progress written down, a commit at the end of every session. The same discipline as one issue per session, from the other side. (Reading Anthropic, 26 November 2025 · free · a model maker describing its own experiments; engineering report, not a controlled study)
- [OpenTelemetry, Overview](https://opentelemetry.io/docs/specs/otel/overview/)
  Where the other meaning of "trace" comes from: a tree of timed spans for one request, the standard way services report what they did. Claude Code can emit traces in this format. Read only the section on traces. (Docs OpenTelemetry (an open standard) · free · specification)

### Learning with an AI tutor

- [Hamsa Bastani and colleagues, Generative AI without guardrails can harm learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/)
  A field experiment with nearly a thousand high-school mathematics students. Unrestricted access to a chat assistant raised practice scores and lowered exam scores once it was taken away; a tutor version with safeguards, including hints instead of answers, largely avoided the harm. This is why the tutor prompts ask before they tell. A correction has since been published, which could not be opened when this page was written. (Paper Proceedings of the National Academy of Sciences, 2025 · free on PubMed Central · peer-reviewed randomised trial)

### Further

- [GitHub Branches for Agentic Coding](https://acatlin.github.io/github-branches/)
  A companion site that goes deeper on branches than this module needs: rebasing, stacked pull requests, and several agents working at once in separate worktrees. Nothing here depends on it. (Course a companion site in the same style · free)

## Wisdom (Communities)

None listed. The course is one week long and the students learn from their own repositories, the demonstrations and the AI tutor prompts; no community was vetted for it. Add one only after reading its moderation rules.

## Gaps

- Whether an author can choose **Request changes** on their own pull request: no GitHub page says either way. Lesson 3 is worded so that it claims neither.
- Loops in issue dependencies: GitHub's pages do not mention them. In a test on 7 December 2026 GitHub refused a loop between two issues and accepted one through three (`instructor/demo/transcripts/a2-cycle.txt`). Re-test before relying on it.
- That a check takes its job's `name:` is observed and implied by GitHub's troubleshooting page, not stated outright.
- Issue forms are in public preview, and their required fields are enforced only in public repositories. Re-check before each run of the course.
- Bastani and colleagues (PNAS 2025), cited on the tutor page: a correction exists that could not be opened. Read it before quoting the study's numbers.
