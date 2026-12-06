# 0004: CUSTOMIZE slots filled outside the engine

**Status:** Accepted (2026-12-05)

## Decision
Project-specific text is a `<!-- CUSTOMIZE:<name> ... --> ... <!-- /CUSTOMIZE -->` block in a project-owned file. An agent fills slots after generation using `docs/customize-prompt.md`; `make kit-check` fails while any `CUSTOMIZE:` marker remains. The engine makes no AI or network calls.

## Alternatives
An AI call inside the generator: rejected (non-deterministic, costs tokens on every run).

## Consequences
Generation is deterministic and testable; token use is bounded to the slots.
