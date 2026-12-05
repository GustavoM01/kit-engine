# CLAUDE.md: Chore Tracker

Local-first mobile app (Flutter, Android + iOS) to track household chores: groups, assignments, status, history and points. Phones sync **without a server**, by exchanging encrypted files through the OS share sheet. The release app requests **zero permissions**.

Read before any work: `docs/brief.md`, `docs/requirements.md`, `docs/architecture.md`, `docs/security.md`, `docs/plan.md`. Decisions: `DECISIONS.md`. Terms: `docs/glossary.md`.

## Hard rules
1. **Zero permissions in release builds.** No INTERNET, Bluetooth, camera, location, storage, contacts, notifications. A permission is added only via an accepted ADR plus an allowlist entry; CI fails otherwise.
2. **No network code.** No HTTP, sockets, analytics, crash reporting, ads, remote config.
3. **DDD + Ports & Adapters**, inward-only: `domain` <- `application` <- `adapters` <- `bootstrap`. Enforced by an architecture test in CI.
4. **Security baseline** in `docs/security.md` is a release blocker, not a wish list.
5. **Tools over tokens.** Every check is a deterministic command (`make`). The project builds, tests and runs without AI.
6. **Simplest thing that works.** No speculative options or abstractions.

## Commands (create in Phase 1, then keep stable)
| Verb | Does |
|---|---|
| `make setup` | generate platforms (first run), `flutter pub get` |
| `make lint` | `dart format` check + `flutter analyze --fatal-infos` |
| `make typecheck` | analyzer (strict casts, strict raw types) |
| `make test` | domain, application (with fakes), widget tests |
| `make arch` | import-boundary test |
| `make security` | gitleaks, osv-scanner on `pubspec.lock`, semgrep (local rules), permission audit |
| `make check` | all of the above; identical to CI |
| `make run` | run on device/emulator |

## Working rules
- Work phase by phase from `docs/plan.md`. One task = one branch = one small PR. Never push to `main`.
- A task is done only when `make check` passes and its acceptance criteria in `docs/plan.md` / `docs/requirements.md` are met. Tick them in `docs/plan.md`.
- Record decisions as ADRs in `docs/adr/` and list them in `DECISIONS.md`. Proposed ADRs become Accepted (or are superseded) in Phase 0.
- New dependency: reason, alternatives, permissions it adds, maintenance cost, in `docs/adr/0005-dependencies.md` and the PR.
- Update `docs/threat-model.md` whenever sync, crypto, storage or permissions change.
- Domain terms from the glossary are used in code names.
- Never read, print, create or commit real secrets or signing keys. Never publish to stores; release is a human step.
- When unsure about security, data handling or an irreversible action: stop and ask.
