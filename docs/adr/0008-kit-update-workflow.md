# 0008: Kit update workflow

**Status:** Accepted (2026-12-05)

## Context
`copier update` can delete files (de-selected options) and can change security standards that the project's threat model was built from. Both must be visible before anything is written.

## Decision
The engine repo provides (Python stdlib script behind `make`):
- `make update-check DEST=…`: runs `copier update --pretend --defaults` and prints a readable report: files to create, modify and delete.
- `make update DEST=…`: runs the same dry run first. If any file would be deleted, it lists them in a clear warning and stops until the user confirms. Then it runs `copier update --defaults`.
- Both print a notice to review `docs/threat-model.md` when a `docs/standards/capability-*.md` file used by the kit changes.
- `make update-all KITS=<file>`: loops over a list of kit folders, running the check and then the update for each.

These live in the engine, not in kits: kits are docs only, and a generated `Makefile` would collide with the project's own task runner. Renovate-driven updates are a later option.

## Consequences
No silent deletions or silent security-standard changes. Documented in `docs/updating.md` (Phase 3).
