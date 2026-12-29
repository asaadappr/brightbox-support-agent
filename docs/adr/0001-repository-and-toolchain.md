# 0001. Repository and toolchain

- **Status:** accepted
- **Date:** 2026-12-29

## Context
This is a learning project built by one developer, so no teammate is there to catch mistakes in
review. It is also interview evidence: the history should show how I work, not only the final code.
The budget is close to zero, so the setup has to fit free tiers. All customers, orders and tickets
are synthetic or from public datasets, so the code and data can be shown openly.

## Options considered

### Repository visibility
1. **Public**: anyone can read it. Pros: free Actions minutes, branch protection on GitHub Free,
   visible to recruiters. Cons: mistakes are public, and a pushed secret must be treated as leaked.
2. **Private**: only invited people can read it. Pros: hidden while it is messy. Cons: GitHub Free
   can't enforce a PR-only rule, Actions minutes are limited, and recruiters can't see it.

### Package manager
1. **uv**: one tool for Python versions, virtual environments and locking. Pros: very fast, lock
   file built in. Cons: newer, so some docs and examples don't cover it.
2. **Poetry**: an established package manager. Pros: mature, widely known, has a lock file.
   Cons: slower, and Python versions are managed separately.
3. **pip + requirements.txt**: the universal default. Pros: works everywhere, nothing new to learn.
   Cons: no real lock file by default, so environments drift.

## Decision
We will use a public GitHub repository with uv, ruff, mypy `--strict` and pytest, and run the same
`make check` locally and in CI. This gives a solo developer automatic review and visible evidence
of the work at no cost.

## Consequences
- **Easier:** `uv.lock` gives my laptop and CI the same package versions. Lint, type and test
  failures show up before merge, and anyone can inspect the PR history.
- **Harder:** strict typing means annotating every function and working around untyped libraries,
  which slows down quick experiments. Even small changes go through a PR.
- **Watch:** secrets and real customer data must never be committed; a pushed key gets rotated, not
  just deleted. `main` needs a ruleset requiring a PR and a passing `check`, because being public
  doesn't enforce that by itself. Revisit this decision if the project ever needs real customer data.
