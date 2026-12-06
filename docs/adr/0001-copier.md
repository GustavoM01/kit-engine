# 0001: Copier as the engine

**Status:** Accepted (2026-12-05)

## Context
Kits must be generated deterministically and must be able to receive later template improvements without losing project work.

## Decision
Use Copier, pinned to `copier==9.19.1` (with `_min_copier_version: "9.19.1"` in `copier.yml`). Copier's unsafe features are banned: `_tasks`, `_migrations` and `_jinja_extensions` are never used, and `--trust` / `--UNSAFE` is never passed. Copier refuses unsafe features without `--trust`, so the ban is enforced by the tool itself.

## Alternatives
- **Cookiecutter:** no update path.
- **Yeoman:** Node, imperative generators.
- **Custom script:** we would rebuild Copier's questionnaire and 3-way update.

## Consequences
`copier update` needs the engine repo tagged (`v0.1.0`, ...) and the kit to be a clean git repo. Answers live in `.copier-answers.yml` and are never edited by hand.
