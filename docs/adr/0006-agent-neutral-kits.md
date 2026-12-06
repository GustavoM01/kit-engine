# 0006: Agent-neutral kits

**Status:** Accepted (2026-12-05)

## Context
Every kit is developed with an AI agent (Claude Code or another), even when the product itself has no AI. Rules must not be locked to one agent.

## Decision
- No `with_claude` question: agent files are always generated.
- `AGENTS.md` (template-owned) holds the rules for any agent. Its first lines say that project-specific rules go in `docs/project-rules.md`, which it links.
- `CLAUDE.md` (template-owned) is a short pointer to `AGENTS.md`.
- `.claude/settings.json` (template-owned) is always included.
- The hard rules are also in `docs/standards/hard-rules.md` (template-owned), so they read the same for humans and agents.
- `docs/project-rules.md` (project-owned) holds project-specific rules.

## Consequences
One rule source for every agent; template updates reach the rules without touching project text.
