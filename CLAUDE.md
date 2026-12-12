# CLAUDE.md: Kit engine

This repo is a **template engine for project kits**. A kit is the set of instruction and context files (CLAUDE.md, brief, requirements, architecture, security baseline, plan, decisions) that a new Claude Code project starts from. Kits contain no application code.

Read first: `docs/spec.md`, `docs/plan.md`, `DECISIONS.md`, `docs/standards-source.md` (standards every kit must carry) and `docs/standards-coverage.md` (where each lives in the templates).

## Hard rules
1. **Tools over tokens.** Generating a kit is a deterministic command (Copier). No AI or network calls at generate time. Tokens are used only to fill `CUSTOMIZE` slots, outside the engine.
2. **Layers never write the same file.** `base`, `nature/<n>`, `stack/<s>`, `capability/<c>` each own their files (see spec, File ownership).
3. **Template-owned vs project-owned** is explicit for every file; project-owned files use `_skip_if_exists` so `copier update` never overwrites customization.
4. **Security baseline** content in templates is never weakened to simplify a template.
5. **Simplest thing that works.** Add a nature or stack only for a concrete project.
6. No Copier `_tasks`, no `--trust`. Pin Copier. Tools use the Python stdlib only.

## Commands
`make new DEST=…`, `make update DEST=…`, `make verify`, `make lint`, `make kit-check DEST=…`, `make golden`.

## Working rules
- One change = one branch = one PR, except docs-only changes and small wording fixes, which are grouped into one batch PR (ADR 0026). Never push to `main`.
- A template change is done only when `make verify` passes locally (generates every combination, runs kit checks, golden test).
- CI runs only when the `milestone` label is added to a PR (template or tool changes headed for a release, workflow or dependency changes) and on manual runs (ADR 0011, 0025); pushes do not re-run it, so re-run once after the last push. Docs-only PRs stay unlabelled.
- Record decisions in `DECISIONS.md` / `docs/adr/`.
- Where text goes: generic text to `base`, nature-specific to `nature/<n>` (e.g. `nature/app`), stack-specific to `stack/<s>` (e.g. `stack/flutter`, the only stack so far; each kit gets only the stack it chose), feature-dependent text (backend, auth, sync, data sensitivity, permissions) to `capability/<c>`, project-specific text becomes a `CUSTOMIZE` slot with guidance.
- Never put real credentials or personal data in templates or fixtures.
