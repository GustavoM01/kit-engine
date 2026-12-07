# 0014: Faster full CI runs

**Status:** Accepted (2026-12-07).

## Context
A full milestone run on a Flutter project took about 16 minutes. Most of it was not checking anything: building the release APK for three CPU types only to read its permissions, compiling scanners from source, and downloading the same packages on every run. Hosted minutes are a budget (ADR 0011).

## Decision
Kits prescribe three things:

- Tools are installed as released binaries or locked packages at a pinned version, verified against a checksum in the repository; nothing is compiled in CI when a released build exists.
- The workflow caches package-manager and build-system downloads and installed tools, keyed on lockfiles and the tool-version file. Caches hold downloads only, and lockfile checks still run on a cache hit.
- The Flutter permission audit builds the release APK for one CPU type. The merged manifest is the same for every CPU type, so the permission list is identical.

## Alternatives
- **Reading the merged manifest without building an APK:** faster still, but it would not audit what actually ships in the packaged app.
- **Leaving it:** every milestone run pays for work that verifies nothing.

## Consequences
The same checks in less time. The size of the gain depends on the project: the one-CPU build matters where native code is compiled per CPU type (no gain was measured on an app without any), and caches only pay off from the second run. Tool upgrades change a version and its checksums together. A poisoned cache is limited by keeping only downloads in it and by the lockfile and checksum checks that still run.
