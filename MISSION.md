# Mission: Issues and pull requests for agentic, customer-focused work, taught to graduate students in week one

## Why
I teach an introductory course on agentic coding with Claude Code and Matt Pocock's skills, to graduate students who build for customers. Within weeks their agent will be writing the code and opening the pull requests, and the course turns to traces and evals. Students cannot judge an agent's work, or measure it, until they can read the two records it is judged against: the issue that says what was asked, and the pull request that shows what was done. One 60-minute class, about 30 minutes of lab, a set of demonstrations and three assignments should give them that footing in week one.

## Success looks like
- A student can install and configure git and the GitHub CLI, create a repository on GitHub, clone it, and push a commit, without help.
- A student turns a customer's message into an issue a teammate or an agent could act on: context, acceptance criteria that can be checked, and what is out of scope.
- A student takes one issue through branch, commits, pull request with a closing keyword, checks, review and merge, and the issue closes itself.
- A student reads a CI run: says what ran, where and why it failed, makes it pass, and can say what CI and CD each guarantee.
- A student draws the dependency diagram of a small set of issues and says which could go to agents at the same time.
- A student hands an issue to Claude Code, judges the pull request that comes back against the issue's acceptance criteria rather than against the green tick, and can name what a trace and an eval would add.
- The instructor can deliver the class from the deck, run each demonstration from a script with a fallback, and hand out three assignments that each have a worked, step-by-step solution.

## Constraints
- Week one of an introductory course. Students arrive with uneven git backgrounds; nothing beyond clone, commit and push is assumed.
- One 60-minute class with live demonstrations, plus about 30 minutes of lab. Setup happens before class.
- Students have Claude Code (Claude Pro) and a GitHub account; laptops run Windows or macOS.
- The practice project is a small Python tool (pytest, standard library only), because the students are data scientists.
- Matt Pocock's skills appear in the last demonstration and in assignment 3 only. Assignments 1 and 2 use plain git and gh.
- Standalone: the sibling site GitHub Branches for Agentic Coding is linked as further reading, nothing depends on it.
- The learning site is public on GitHub Pages. The deck, the demonstration scripts and all worked solutions stay in `instructor/`, out of the public repository.
- Every command and every claim is checked against official documentation and a real run before it ships.

## Out of scope
- Rebase, cherry-pick, stacked pull requests and other history editing.
- Forks and contributing to other people's repositories.
- GitHub Projects, milestones as planning tools, and project-management layers.
- Advanced Actions: matrices, secrets, reusable workflows, deployment environments beyond Pages.
- Supply-chain dependency graphs (Dependabot, SBOMs). "Dependency" here means a dependency between pieces of work.
- Trace and eval tooling itself, which later weeks teach. This week only shows where traces and evals attach.
