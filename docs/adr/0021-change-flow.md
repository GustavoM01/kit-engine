# 0021: Sized flow for changes after the first plan

**Status:** Accepted (2026-12-09).

## Context
A kit is strong at the start: brief, requirements with acceptance criteria, architecture, threat model and a phased plan exist before code. After that, `AGENTS.md` only said an idea moves from `docs/backlog.md` into `docs/plan.md`. Nothing required a requirement with acceptance criteria, or a look at architecture and threat model, before a new feature was coded, so those docs drift from the code. All four of the owner's apps are past kit creation, so most of their future work takes this path. The 2026-12-09 evaluation of AWS AI-DLC (each step enriches the context of the next) and BMAD (route work by size) pointed at the gap, and the owner asked to apply the ideas that improve quality.

## Decision
Template-owned `AGENTS.md` gets a section "Changes after the first plan" with three sizes:
- **Small** (fix, refactor, wording or visual tweak; no change to acceptance criteria, data flows, permissions, dependencies or external services): no docs step; a bug fix starts with a failing test.
- **Feature** (fits one PR, about 500 changed lines without tests): requirement and acceptance criteria first, then a check of architecture, threat model, data inventory and glossary, then the plan task; docs and code in the same PR.
- **Large** (more than one PR, or a new bounded context, capability, permission or external service): the same as a new plan phase in a docs-only PR first; the owner answers open questions before code.

When unsure, the larger size applies. App kits also state that requirement ids are never reused and dropped requirements keep their id.

## Alternatives
- **Full flow for every change:** too slow for fixes; agents would skip it.
- **A plan file and owner approval per step (AI-DLC appendix prompts):** doubles the stops; the owner stops only for feedback and open questions.
- **A separate ticket tree (BMAD):** a second source of truth beside requirements and plan.

## Consequences
Feature PRs carry docs changes with the code. The 500-line threshold is a guide, not a check. Requirement ids become stable, which the requirement-to-test trace check relies on. Existing kits get the section with `copier update`.
