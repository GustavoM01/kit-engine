# 0010: Update dry run in a throwaway clone

**Status:** Accepted (2026-12-06). Amends the dry-run mechanism in ADR 0008; the rest of 0008 stands.

## Context
ADR 0008 planned the update report on `copier update --pretend`. With Copier 9.19.1, `--pretend` on update prints only the target version, not the files it would create, change or delete, so it cannot drive the deletion warning or the threat-model notice.

## Decision
`tools/update_kit.py` clones the kit into a temporary directory, runs the real `copier update --defaults` there, and reads `git status` of the clone to report created, modified and deleted files and leftover conflict markers. The user's kit is untouched until the report is shown and any deletion is confirmed; then the same update runs in the kit.

## Consequences
The report is exactly what the update will do. The kit must be a clean git repository (Copier requires that for updates anyway). Each update renders twice, which takes a few seconds.
