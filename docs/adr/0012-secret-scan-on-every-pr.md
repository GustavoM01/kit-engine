# 0012: Secret scan on every PR

**Status:** Accepted (2026-12-07). Amends ADR 0011; the rest of 0011 stands.

## Context
ADR 0011 moved every CI check to milestone PRs. On other PRs the secret scan then ran only in the pre-commit hook, which exists only where `make setup` was run (not in every agent session). A committed secret is the one defect that cannot wait for the next milestone.

## Decision
Kits require a separate secret-scan job that runs on every PR. It installs only the pinned secret scanner and scans the history, on Linux, with a short timeout. Everything else stays in the milestone-gated job.

## Consequences
About one hosted minute per PR push instead of zero. Secrets are caught before merge on every PR. The engine itself has no secret-scan tooling and its repository is public, so its own workflow is unchanged.
