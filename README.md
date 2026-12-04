# Kit engine

Generates **project kits**: the instruction and context files a Claude Code project starts from, by project nature (app, research, data, planning, other) and tech stack. Templates are reused deterministically; Claude only fills the marked project-specific sections.

## Using it (once built)
```sh
make new DEST=../my-project      # answer: name, nature, stack, description
# fill CUSTOMIZE slots: paste ../my-project/docs/customize-prompt.md into Claude
make kit-check DEST=../my-project
# push ../my-project as a new repo, open it in Claude Code, paste docs/kickoff-prompt.md
```

## This repo, now
Specification only; built by Claude Code following `docs/kickoff-prompt.md`.

| File | Purpose |
|---|---|
| `CLAUDE.md` | Rules for the session building the engine |
| `docs/spec.md` | Layers, file ownership, slots, questionnaire, commands, verification |
| `docs/plan.md` | Phases with acceptance criteria |
| `DECISIONS.md` | Proposed decisions |
| `docs/project-instructions.md` | Suggested replacement for the claude.ai Project instructions |
| `fixtures/chore-tracker/` | Reference kit (hand-written) to extract the first templates from |
