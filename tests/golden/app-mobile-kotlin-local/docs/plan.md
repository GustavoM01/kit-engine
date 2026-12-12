# Plan

Each task is one PR verified with `make check` locally; docs-only and small style or wording changes are grouped into one batch PR (`AGENTS.md`). The last PR of each phase carries the `milestone` label, which runs CI; a phase ends with that run green and its boxes ticked.

## Phase 0: Confirm decisions

- [ ] Review Proposed ADRs; accept, amend or supersede. Pin tool and runtime versions.
- [ ] Resolve or explicitly defer every item in `docs/open-questions.md`.

**AC:** `DECISIONS.md` lists only Accepted ADRs; open questions resolved or deferred explicitly.

## Phase 1: Foundation (no features)

- [ ] Project skeleton following the stack standards (Gradle wrapper with checksum, version catalog, Compose app module, lint and compiler warnings as errors, dependency locking); lockfile committed.
- [ ] Task runner verbs (`setup`, `lint`, `typecheck`, `test`, `arch`, `trace`, `security`, `check`, `run`).
- [ ] Architecture test with a self-test proving it catches a violation.
- [ ] CI: secret scan on every PR, full check only on PRs labelled `milestone` and on manual runs (base standards, CI usage); SHA-pinned actions, read-only token, secret scan, dependency audit, SAST, SBOM; automated dependency updates (grouped, labelled `milestone`); pre-commit.
- [ ] `.gitignore` for secrets, `.env.example` with fake values, `docs/data-inventory.md` complete.

**AC:** CI green on an empty project (milestone PR); an unlabelled PR runs only the secret scan; a domain file importing a framework makes `make arch` fail; a requirement missing from the plan makes `make trace` fail; a committed fake secret makes `make security` fail.

<!-- CUSTOMIZE:plan-phases
Add the feature phases after Phase 1 (usually 3-5), then a final "Release readiness" phase.
Each phase: "## Phase N: Name (requirement ids)", 2-5 task checkboxes small enough for one PR each, and an "**AC:**" line with observable acceptance criteria.
Order by risk and dependency: core domain first, integrations later. Include threat-model updates in the phases that change data flows.
End the first feature phase that gives a usable build with a task "Living docs: overview, backlog, look and design (AGENTS.md)".
-->
(Feature phases not written yet.)
<!-- /CUSTOMIZE -->
