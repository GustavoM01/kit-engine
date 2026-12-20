# 0029: The owner signs the DPIA before the first release

**Status:** Accepted (2026-12-20). Amends rule 5 of [0028](0028-rules-from-heyb-review.md).

## Context
ADR 0028 made the owner sign the DPIA before Phase 1 and allowed no special-category data to be stored or sent before that. On HeyB the owner asked for it to move: the app is first built and tried to see whether it works and is worth releasing, and the legal steps are done before it reaches the public. During that time the only person whose data is in the app is the owner.

## Decision
In `capability-data-special.md` the sign-off becomes a pre-release check.

- The DPIA is still drafted before Phase 1, so the design follows it.
- The owner signs it (name, date) before the first release: before any build goes to someone other than the owner (a store, a test track, a shared install) and before any other person's special-category data is stored or sent. After that, again after every change to it.
- Until it is signed, the project is built and tried with the owner's own or made-up data only.
- An agent never signs it. An unsigned DPIA stays an item in `docs/open-questions.md` and a task in the release phase of `docs/plan.md`.

The threat row and the header of `docs/dpia.md` in new kits say the same.

## Alternatives
- **Keep the sign-off before Phase 1:** it blocks building on a signature that protects nobody yet, since no other person's data exists.
- **Drop the sign-off:** the residual risk to people would never be accepted by anyone.
- **Sign before the backend phase:** closer to the first copy of the data on a server, but the owner asked for one check before release, and the data is still only the owner's.

## Consequences
The technical rules for this data do not change: encryption at rest, the fail-closed check, access control and audit apply from the first build. A project that shares a build with a tester before the sign-off breaks this rule, so the release phase carries the task. Capability standard changed, so kit updates show the threat-model review notice.
