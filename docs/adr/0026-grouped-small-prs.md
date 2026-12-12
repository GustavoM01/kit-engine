# 0026: Group docs-only and small changes into one batch PR

**Status:** Accepted (2026-12-12). Amends [0021](0021-change-flow.md) (Small changes no longer get a PR each).

## Context
Kits said "one task = one branch = one small PR". Every PR in an app repo runs the secret scan at least once (each job is billed as at least a minute) and needs the owner's merge tap, so a string of typo, wording and style fixes costs minutes and attention out of proportion to its risk. Gus asked on 2026-12-12 to group documentation and small style changes. The full check is already label-only (ADR 0025), so the remaining per-PR cost is the secret scan and the merge.

## Decision
- Docs-only changes and Small changes (ADR 0021: fixes, refactors, wording, style or visual tweaks) that need neither the `milestone` label nor an independent review go on one batch branch, one commit per change, `make check` passing after each.
- The branch is pushed freely (no workflow runs on a branch push); its PR is opened once, when the batch reaches about 300 changed lines or ten changes, before the PR that closes a phase, or when the owner asks.
- Features, milestone PRs and changes to permissions, cryptography, authentication, personal-data storage, external services, dependencies, CI workflows or release configuration keep their own PR.
- No workflow changes. The engine follows the same rule for its docs-only PRs.

Kits get this through `docs/standards/base.md` (Grouped PRs), `AGENTS.md`, the kickoff prompt and, for new kits, the `docs/plan.md` intro.

## Alternatives
- **`paths-ignore` for docs on the secret scan:** saves about a minute per docs PR but lets a secret pasted into a doc reach `main` unscanned when pre-commit is not installed. Rejected.
- **`paths-ignore` on the full check:** no effect; it already runs only when the `milestone` label is added.
- **Batch features too:** larger diffs are harder to review and to revert; features stay one PR each.

## Consequences
Fewer PRs and merge taps; a batch PR mixes unrelated small changes, so its body lists each one and each keeps its own commit for reverting. A batch that sits too long delays fixes, hence the size limits and the phase-end trigger. Existing projects get the wording with `copier update`; no setup needed.
