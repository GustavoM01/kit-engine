# Kickoff prompt (paste into Claude Code on the engine repo)

You are building the kit engine in this repository. Read `CLAUDE.md`, `docs/spec.md`, `docs/plan.md`, `DECISIONS.md`, `docs/standards-source.md`, and skim `reference/example-kit/` (source material to extract templates from).

Do Phase 0: check the proposed decisions against current Copier documentation (especially how to render layer folders conditionally, `_skip_if_exists`, update behaviour, and applying multiple templates to one destination). Recommend accept/amend for each, pin Copier and Python versions, list open points with defaults. Stop and wait for my confirmation.

Then work phase by phase from `docs/plan.md`, one small PR per task, each verified with `make verify`. Never add AI or network calls to generation, never use Copier `_tasks`, never weaken security content in templates.
