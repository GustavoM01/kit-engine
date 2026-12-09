# 0022: Requirement trace check in app kits

**Status:** Accepted (2026-12-09).

## Context
App standards say requirement ids are referenced from `docs/plan.md` and test names, but nothing verifies it, so a requirement can be planned and never tested, or tested under a stale id. Both methods evaluated on 2026-12-09 (AWS AI-DLC, BMAD's test module) ask for traceability from requirement to test; neither gives a deterministic check. Hard rule 1 wants checks to be commands. ADR 0021 made requirement ids stable.

## Decision
App kits define a new verb, `make trace`, part of `make check`, in template-owned `docs/standards/nature-app.md` (rules) and the stack standards (test folders, script location):
- every id defined in `docs/requirements.md` is in `docs/plan.md` (ranges count) and every id in the plan is defined;
- once every phase naming an id is closed, the id appears in a test name or a comment on a test;
- a requirement that only a manual check can prove carries a `Trace: manual` line and is exempt from the test rule;
- dropped requirements are skipped; open-phase and manual ids are listed, not failed;
- the script uses the standard library of a language the project already has and has a self-test.

The script is written in each project, like the architecture test, because kits are docs only (ADR 0005).

## Alternatives
- **Ship one script in the kit:** one implementation for all projects, but kits would carry code and assume a Python runtime in every stack; revisit if the per-project scripts drift.
- **Run it from the engine against a project (`make trace DEST=`):** could not be part of the project's own `make check` or CI.
- **Check ids only in the plan:** misses the case that matters, a closed phase with an untested requirement.
- **Fail on unknown ids in tests:** short ids such as `n1` appear in test data; too many false alarms.

## Consequences
Each app writes a small script and adds the verb in its next milestone PR; until then `copier update` only changes wording. Tests must carry requirement ids, which some existing tests do not yet. An id in a test name shows the requirement is exercised, not that every acceptance criterion is covered; the milestone review (ADR 0020) reads for that.
