# Chore Tracker

Local-first household chore tracker for Android and iOS. No server, no accounts, zero app permissions; phones sync by exchanging encrypted files.

This repository starts as a **project kit**: instructions and context for Claude Code (or a human team) to implement the app phase by phase.

| File | Purpose |
|---|---|
| `CLAUDE.md` | Rules, commands and working agreement for Claude Code |
| `docs/brief.md` | Problem, users, scope, non-goals |
| `docs/requirements.md` | Requirements with acceptance criteria |
| `docs/architecture.md` | Stack, layers, domain model, sync protocol, ports |
| `docs/security.md` | Security baseline (release blocker) |
| `docs/plan.md` | Phases 0-6 with tasks and acceptance criteria |
| `DECISIONS.md`, `docs/adr/` | Proposed decisions, confirmed in Phase 0 |
| `docs/threat-model.md` | STRIDE threats and planned mitigations |
| `docs/glossary.md` | Ubiquitous language |
| `docs/open-questions.md` | Questions to settle in Phase 0, with defaults |
| `docs/kickoff-prompt.md` | First message to paste into Claude Code |
| `.claude/settings.json` | Claude Code denies: secrets, force-push, store releases |

## Start
1. Open this repo in Claude Code.
2. Paste `docs/kickoff-prompt.md`.
