# Example Project

An example project used only to test the kit engine.

This repository starts as a **project kit**: instructions and context for a coding agent (or a human team) to implement the project phase by phase. The kit contains no application code yet.

## Start

1. Open this repository with your coding agent.
2. Paste [docs/kickoff-prompt.md](docs/kickoff-prompt.md).

## Files

| File | Purpose | Owner |
|---|---|---|
| [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md) | Rules for agents and humans | template |
| [docs/standards/](docs/standards/) | Hard rules and standards for the chosen layers | template |
| [docs/project-rules.md](docs/project-rules.md) | Project-specific rules | project |
| [docs/brief.md](docs/brief.md) | Problem, users, scope, non-goals | project |
| [docs/requirements.md](docs/requirements.md) | Requirements with acceptance criteria | project |
| [docs/architecture.md](docs/architecture.md) | Project architecture: domain model, ports, flows | project |
| [docs/plan.md](docs/plan.md) | Phases with tasks and acceptance criteria | project |
| [DECISIONS.md](DECISIONS.md), [docs/adr/](docs/adr/) | Decisions | project (ADR template: template) |
| [docs/threat-model.md](docs/threat-model.md) | STRIDE threats and mitigations | project |
| [docs/data-inventory.md](docs/data-inventory.md) | Personal data stored, retention, export, deletion | project |
| [docs/glossary.md](docs/glossary.md) | Ubiquitous language | project |
| [docs/open-questions.md](docs/open-questions.md) | Questions for Phase 0, with defaults | project |
| [docs/overview.md](docs/overview.md), [docs/backlog.md](docs/backlog.md), [docs/look-and-design.md](docs/look-and-design.md) | Living docs, filled at the maturity point (AGENTS.md) | project |
| [SECURITY.md](SECURITY.md) | Vulnerability reporting | template |

## Template updates

Generated from the kit engine; the template version is in `.copier-answers.yml`. Template-owned files are updated with `make update-check DEST=<this repo>` and then `make update DEST=<this repo>` from the kit engine. Project-owned files are never overwritten.
