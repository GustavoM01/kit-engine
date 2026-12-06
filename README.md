# Kit engine

Generates **project kits**: the instruction and context files a Claude Code project starts from, by project nature (app, research, data, planning, other), tech stack and capabilities (backend, auth, sync, data sensitivity...). Templates are reused deterministically; Claude only fills the marked project-specific sections.

## Using it (once built)

```sh
make new DEST=../my-project      # answer: name, nature, stack, description
# fill CUSTOMIZE slots: paste ../my-project/docs/customize-prompt.md into Claude
make kit-check DEST=../my-project
# push ../my-project as a new repo, open it in Claude Code, paste docs/kickoff-prompt.md
```

## This repo, now
Decisions accepted (Phase 0); engine being built phase by phase from `docs/plan.md`.

| File | Purpose |
|---|---|
| `CLAUDE.md` | Rules for the session building the engine |
| `docs/spec.md` | Layers, file ownership, slots, questionnaire, commands, verification |
| `docs/plan.md` | Phases with acceptance criteria |
| `DECISIONS.md` | Accepted decisions (ADRs in `docs/adr/`) |
| `docs/standards-source.md` | Standards every kit must carry (principles, architecture, security baseline, DX) |
| `docs/project-instructions.md` | Suggested replacement for the claude.ai Project instructions |
| `docs/standards-coverage.md` | Where each standard lives in the templates |
| `docs/updating.md`, `CHANGELOG.md` | How kits pull template updates; template versions |
| `template/`, `includes/`, `copier.yml` | The Copier template: layers, shared snippets, questionnaire |
| `tools/`, `tests/` | Kit checks, verify, answers files, golden snapshots, filled-slot fixture |
