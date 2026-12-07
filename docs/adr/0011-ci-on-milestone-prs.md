# 0011: CI only on milestone PRs

**Status:** Accepted (2026-12-07).

## Context
Kits told agents to open one small PR per task with CI on each, and the engine ran CI on every PR and on every push to `main`. With several projects this used up the free GitHub Actions minutes.

## Decision
CI runs only on pull requests that carry the `milestone` label and on manual runs (`workflow_dispatch`). No `push` or scheduled triggers. The gate is a job-level `if`, so unlabelled PRs create a skipped job that uses no minutes.

A PR is a milestone when it closes a phase, prepares a release, or changes dependencies, CI workflows, permissions, cryptography, authentication or release configuration. Automated dependency PRs are grouped and labelled by their configuration. Every PR still passes `make check` (kits) or `make verify` (engine) locally first, and releases are cut only from a green milestone run.

Kits carry the rule in `docs/standards/base.md` (CI usage) and `AGENTS.md`; the engine applies it in its own workflow.

## Alternatives
- GitHub milestones or release branches as the marker: more ceremony than a label for a single-owner project.
- Path filters only: still runs on most task PRs.
- Self-hosted runners: new machine to secure and maintain.

## Consequences
Far fewer runs. A defect in an unlabelled PR is caught locally or, at the latest, by the next milestone run, which checks the whole tree. No security check is removed: the same checks run, at milestones and before any release. Existing kits get the rule through `copier update`; their existing workflow files are project code and must be edited once to match.
