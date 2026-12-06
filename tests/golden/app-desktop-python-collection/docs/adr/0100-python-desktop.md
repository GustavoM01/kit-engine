# 0100: Python for the desktop app

**Status:** Proposed (confirm in Phase 0)

## Context

<!-- CUSTOMIZE:python-desktop-context
Two to four sentences: who uses the app on which operating systems (name the target ones), team size, and why Python with a pure, toolkit-independent domain fits this project.
-->
(Context not written yet.)
<!-- /CUSTOMIZE -->

## Decision

Python (one CPython version, pinned in CI) with `uv` and a committed lockfile. Domain and application are plain Python; the UI toolkit (PySide6 unless Phase 0 decides otherwise) appears only in UI adapters and bootstrap. Local data in SQLite in the per-user data directory; secrets in the operating system credential store.

## Alternatives

- **Flutter desktop:** one UI codebase with mobile, but weak data analysis libraries.
- **Tauri or Electron with TypeScript:** polished web UI; thinner analysis tooling; Electron ships a browser to keep patched.
- **Native toolkit per operating system:** best integration, one codebase per system.

## Consequences

The Python ecosystem for data collection and analysis is available behind ports. Type safety depends on strict `pyright` and lint settings staying on. Packaging and signing per operating system are extra steps, done by a human. Dependencies with native code need review.
