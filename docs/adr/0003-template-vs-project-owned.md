# 0003: Template-owned vs project-owned files

**Status:** Accepted (2026-12-05)

## Context
`copier update` 3-way merges template changes into the kit. Customized documents would conflict on every template change.

## Decision
Every generated file is either template-owned (always regenerated) or project-owned (created once with CUSTOMIZE slots, listed in `_skip_if_exists`).

Verified behaviour with Copier 9.19.1:
- Customized project-owned files are untouched by `copier update`.
- Uncustomized project-owned files also stay as generated; they do not receive later template improvements. Keep project-owned files thin; evolving guidance belongs in template-owned standards files.
- A deleted project-owned file is recreated on the next update. Write "Not applicable" in a section instead of deleting the file.
- Changing an answer deletes the files of the de-selected option, customized or not. The update command lists deletions and stops until confirmed (see ADR 0008).

## Alternatives
Let `copier update` 3-way merge customized docs: rejected (constant conflicts).

## Consequences
Project-specific rules cannot live in template-owned files: they go in `docs/project-rules.md` (project-owned), linked from `AGENTS.md` (template-owned).
