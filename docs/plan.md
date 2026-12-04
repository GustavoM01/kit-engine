# Plan

## Phase 0: Confirm decisions
- [ ] Review decisions 0001-0005 against current Copier docs (multi-template vs single template with conditionals; `_skip_if_exists`; update behaviour). Accept or amend.
- [ ] Pin Copier and Python versions.
**AC:** `DECISIONS.md` Accepted; open points listed with a default.

## Phase 1: Engine skeleton
- [ ] `copier.yml` with the questionnaire (spec); answers validation.
- [ ] `tools/kit_check.py` (stdlib) + tests.
- [ ] Makefile verbs; CI (SHA-pinned actions, read-only token) running `make lint verify`.
**AC:** `make new` produces an empty-but-valid kit for `nature=other`; `kit_check` catches each failure type in its tests.

## Phase 2: base + nature/app + stack/flutter (from the chore fixture)
- [ ] Extract `base` from `fixtures/chore-tracker/` (CLAUDE.md skeleton, DECISIONS, ADR + threat-model templates, SECURITY, PR template, plan skeleton, open questions, kickoff + customize prompts, settings).
- [ ] Extract `nature/app` (DDD / ports & adapters rules, requirements format, app security baseline).
- [ ] Extract `stack/flutter` (layout, make verbs, permission audit, candidate deps, MASVS items, Flutter ADR).
- [ ] Chore-specific text → CUSTOMIZE slots with guidance.
- [ ] `tests/answers/chore-tracker.yml`, golden snapshot.
**AC:** generating with the chore answers and filling the slots yields a kit equivalent to the fixture; `make verify` green.

## Phase 3: Update path
- [ ] Change a template-owned file, run `make update` on a generated kit: change arrives, project-owned files untouched.
- [ ] `CHANGELOG.md`, git tags for template versions, `docs/updating.md`.
**AC:** documented and tested update of a kit from v0.1.0 to v0.2.0.

## Phase 4+: Catalog growth (one PR each, only with a real project)
Candidates: `nature/research`, `nature/data` + `stack/python-data`, `nature/planning`, `app_kind=backend` + `stack/python-backend`, `app_kind=web` + `stack/typescript-web`, `app_kind=multi` (composition of two stacks).
**AC per entry:** answers file, CI combination, docs entry, one real kit generated from it.
