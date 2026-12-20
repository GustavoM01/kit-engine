# Plan

## Phase 0: Confirm decisions
- [x] Review decisions 0001-0005 against current Copier docs (multi-template vs single template with conditionals; `_skip_if_exists`; update behaviour). Accept or amend.
- [x] Pin Copier and Python versions.
**AC:** `DECISIONS.md` Accepted; open points listed with a default.

## Phase 1: Engine skeleton
- [x] `copier.yml` with the questionnaire (spec); answers validation.
- [x] `tools/kit_check.py` (stdlib) + tests.
- [x] Makefile verbs; Python-only lint (`yamllint`, `pymarkdownlnt`); CI (SHA-pinned actions, read-only token) running `make lint verify`.
**AC:** `make new` produces an empty-but-valid kit for `nature=other`; `kit_check` catches each failure type in its tests.

## Phase 2: base + nature/app + stack/flutter + capabilities (from reference/example-kit)
- [x] Extract `base` from `reference/example-kit/` (CLAUDE.md skeleton, DECISIONS, ADR + threat-model templates, SECURITY, PR template, plan skeleton, open questions, kickoff + customize prompts, settings).
- [x] Extract `nature/app` (DDD / ports & adapters rules, requirements format, app security baseline).
- [x] Extract `stack/flutter` (layout, make verbs, permission audit, candidate deps, MASVS items, Flutter ADR).
- [x] Capability options (`backend`, `auth`, `sync`, `offline_first`, `data_sensitivity`, `permission_budget`) as small conditional files; validators for invalid combinations.
- [x] Project-specific text → CUSTOMIZE slots with guidance.
- [x] Answers files and golden snapshots for the v1 combinations (spec, Verification).
- [x] Every item in `docs/standards-source.md` is covered by a template for the applicable nature/stack (checklist in the PR).
- [x] Delete `reference/example-kit/` (its project text lives on as the filled-slot fixture `tests/filled/app-mobile-flutter-local/`).
**AC:** `app-mobile-flutter-local` + filled slots yields a kit equivalent in content to the reference; the `baas-oidc` combination renders its auth/backend/sync sections and omits local-only ones; `make verify` green.

## Phase 3: Update path
- [x] `tools/update_kit.py` behind `make update-check` / `make update`: dry-run report, deletion warning that stops until confirmed, threat-model notice when a capability standards file changed.
- [x] `make update-all KITS=…`: loop over kit folders, check then update.
- [x] Change a template-owned file, run `make update` on a generated kit: change arrives, project-owned files untouched.
- [x] `CHANGELOG.md`, git tags for template versions, `docs/updating.md`. (v0.1.0 tagged)
**AC:** documented and tested update of a kit from v0.1.0 to v0.2.0.

## Phase 4+: Catalog growth (one PR each, only with a real project)
- [x] `app_kind=desktop` + `stack/python-desktop`.
- [x] Capability `data_collection: external` (source register, terms, rate limits, untrusted content), for the same project.
- [x] `stack/kotlin-android` (native Android, Jetpack Compose), for an existing app adopting a kit.

Candidates: `nature/research`, `nature/data` + `stack/python-data`, `nature/planning`, `app_kind=backend` + `stack/python-backend`, `app_kind=web` + `stack/typescript-web`, `app_kind=multi` (composition of two stacks).
**AC per entry:** answers file, CI combination, docs entry, one real kit generated from it.

## Backlog

Open items that are not a phase task yet. Remove an item when it is done.

- [ ] **Weekly kit update check (ADR 0027) working in every app repo.** Owner only: in each app repository (beasy, cosmo, parapam, rekollu, hey-b, Sia) turn on Settings > Actions > General > "Allow GitHub Actions to create and approve pull requests"; without it the weekly run fails when it tries to open its PR. Then check each repo's first Monday run: it either ends quietly (kit up to date) or opens a `kit-update/<tag>` PR. A run that stops on deletions or workflow changes is updated by hand with `make update` (`docs/updating.md`).
