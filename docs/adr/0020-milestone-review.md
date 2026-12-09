# 0020: Independent review of milestone PRs

**Status:** Accepted (2026-12-09).

## Context
Kits tell agents to open small PRs verified by `make check`, and the owner has them merged automatically. `make check` proves formatting, types, tests, layer rules and scans, but nothing reads the change for wrong behaviour, missed acceptance criteria or unsafe handling the scanners do not model. An evaluation of two AI development methods (AWS AI-DLC and BMAD) on 2026-12-09 found this to be the largest quality gap; BMAD closes it with a review by a session that did not write the code. The owner asked to apply the ideas that improve quality.

## Decision
Template-owned `docs/standards/base.md` gets a "Milestone review" section, with a working rule in `AGENTS.md` and a Review section in the PR template:
- reviewed PRs: those that close a phase, prepare a release, or change permissions, cryptography, authentication, personal-data storage or an external service; automated dependency updates are exempt;
- reviewer: someone who did not write the change, a person or a fresh agent session without the writing session's conversation, using the agent's review commands where it has them;
- scope: everything merged since the previous phase closed;
- findings fixed in the PR or listed there with a reason and a backlog row; findings against the security baseline or a hard rule are never deferred;
- the review adds to `make check` and CI and replaces neither.

## Alternatives
- **Review every PR:** costs tokens and time on changes `make check` already bounds; the phase review reads them all at once.
- **Ship review skills in the kit:** agents already carry review commands; a templated skill would be agent-specific (ADR 0006) and one more thing to maintain.
- **Owner reviews by hand:** stays possible (it is the fallback without an agent) but is not how the owner works today.

## Consequences
One more step before a phase closes, done by an agent session, with its result written in the PR. The review is not deterministic, so it is a supplement and no gate depends on it alone. Existing kits get the rule and the PR template with `copier update`.
