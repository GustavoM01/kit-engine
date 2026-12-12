# 0024: One Flutter version for every Flutter kit

**Status:** Accepted (2026-12-12).

## Context
Each Flutter project picked its own version when it started: beasy and Parapam pin Flutter 3.50.2 in `pubspec.yaml` (`environment: flutter: 3.50.2`), Cosmo pins 3.50.3 in its CI and `make setup` and none in `pubspec.yaml`. An exact pubspec pin makes `flutter pub get` fail on any other SDK, so one computer cannot build all projects with one Flutter install. Kit standards only said "version pinned in CI", so nothing kept projects aligned.

## Decision
- The engine sets the Flutter and Dart versions once, as `flutter_version` and `dart_version` in `copier.yml` (`when: false`, so never asked and never stored in a kit's answers; `copier update` always renders the current value).
- Template-owned `docs/standards/stack-flutter.md` states the version and the rule: pin it exactly in `pubspec.yaml`; CI and `make setup` read it from there (or from one tool-versions file that matches); a kit update that changes it is the project's upgrade PR. A project that must differ records why in an ADR.
- New kits' ADR 0100 names the version (project-owned, so existing ADRs are updated in the upgrade PR).
- Bumping is a normal engine PR: change the two values, regenerate golden files, release.

## Alternatives
- **Per-project pins (status quo):** drifts, as seen.
- **A template-owned version file in kits (`.fvmrc` or similar):** a second source next to `pubspec.yaml` that CI would have to read; kits stay docs-only (ADR 0005).
- **Lower bound only (`flutter: ">=3.50.2"`):** no pub failure, but CI and local builds can silently use different SDKs.
