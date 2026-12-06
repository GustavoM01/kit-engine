# 0002: Composition by file ownership in one template

**Status:** Accepted, amended (2026-12-05)

## Context
Kits combine `base`, one `nature`, one `stack` and zero or more `capability` options. Merging fragments into shared files needs merge logic and is hard to test.

## Decision
- **One Copier template.** No multi-template fallback: Copier's rule is one template per git repo (tags are repo-wide), and each extra template needs its own answers file and its own update run.
- **Source tree mirrors destination paths.** Copier maps a source path to the same destination path, so layer folders cannot be mounted at the kit root.
- **File names carry the layer**, e.g. `docs/standards/nature-app.md`, `docs/standards/stack-flutter.md`, `docs/standards/capability-sync-file-exchange.md`.
- **Each non-base layer has one templated `_exclude` block** in `copier.yml` that excludes its files unless the answers select it.
- **Layers never write the same file.** `make verify` fails if a file is claimed by two layers' blocks.
- **Skipped questions still render with their default.** Every app-only question defaults to `none` / `false`, and every condition also checks `nature == 'app'`. The `other-minimal` golden test proves no app file leaks.

## Alternatives
- Separate templates applied in sequence: rejected (one repo per template, separate update runs).
- Merging fragments into shared files: rejected (merge logic, conflicts).

## Consequences
Layer ownership is readable in one place (`copier.yml`). Adding a layer = files with the layer in their name + one `_exclude` block + an answers file.
