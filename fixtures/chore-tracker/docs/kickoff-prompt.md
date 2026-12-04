# Kickoff prompt for Claude Code

Paste this as the first message of a Claude Code session on this repository.

---

You are implementing the Chore Tracker app in this repository. Start by reading `CLAUDE.md`, then `docs/brief.md`, `docs/requirements.md`, `docs/architecture.md`, `docs/security.md`, `docs/plan.md`, `DECISIONS.md`, `docs/adr/`, `docs/threat-model.md`, `docs/open-questions.md` and `docs/glossary.md`.

Then do **Phase 0** from `docs/plan.md`:
1. Check each Proposed ADR against current reality (latest Flutter stable, current versions of the candidate packages, and whether each package adds any Android permission or iOS usage description). Report findings.
2. List the open questions with your recommended answers.
3. Stop and wait for my confirmation before changing ADR statuses or starting Phase 1.

After that, work one phase at a time, one small PR per task, each verified with `make check` and the acceptance criteria. Never weaken the zero-permission rule, the layer rules or the security baseline to make something pass; stop and ask instead.
