# 0025: Full check once per milestone label; other operating systems only for releases

**Status:** Accepted (2026-12-12). Amends [0011](0011-ci-on-milestone-prs.md) and [0012](0012-secret-scan-on-every-pr.md).

## Context
Gus ran out of GitHub Actions minutes again in December (about 2,800 Linux and 190 Windows minutes by Dec 12). The usage report and run history showed:

- Workflows triggered on `synchronize`, so every push to a PR labelled `milestone` ran the full check again. On Dec 12 Cosmo ran it about 15 times on one PR (~150 minutes) and Parapam used 120 minutes the same way. Dependabot rebases of a labelled PR did the same.
- Agents often started a manual run and a label run for the same commit; the concurrency group (`github.ref`) differs between the two, so neither cancelled the other.
- Sia ran two Windows jobs (minutes count double) on every milestone push.
- Dependabot was already monthly and grouped everywhere; weekly would cost more.

## Decision
- The full check workflow triggers on `pull_request: types: [labeled]` and `workflow_dispatch` only. Its job runs when the added label is `milestone` or on a manual run. After the last push to a labelled PR, the agent re-runs it once with `gh workflow run ci.yml --ref <branch>` before merging.
- The secret scan moves to its own workflow on every PR event, so pushes are still scanned.
- Concurrency is per branch (`github.head_ref || github.ref_name`), shared by label and manual runs; other labels get their own group so they never cancel a running check.
- Milestone runs use Linux when the code and tests run there. Windows or macOS jobs (target-system check, package build) run only when the `release` label is added and on manual runs.

Kits get this through `docs/standards/base.md` (CI usage), `AGENTS.md` and the desktop stack standards; the engine's own CI follows it.

## Alternatives
- **Keep `synchronize`, ask agents to push less:** depends on discipline; the runs above happened despite the milestone rule.
- **Weekly grouped Dependabot:** more update PRs, more full runs.
- **Windows on every milestone:** about four times the cost per run for a desktop app.

## Consequences
A labelled PR can gain commits after its green run; the re-run after the last push is a rule in `AGENTS.md`, not enforced by GitHub. Windows-only problems show up at the release PR or a manual run. Existing projects pick up the wording with `copier update`; the beasy, Parapam, LearnApp (rekollu), Cosmo and Sia workflows were changed directly on 2026-12-12.
