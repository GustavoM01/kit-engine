# 0027: Weekly kit update check in every kit

**Status:** Accepted (2026-12-12). Amends ADR 0005 (kits now carry one workflow file), ADR 0008 (updates can also start from the kit) and ADRs 0011 and 0025 (one scheduled workflow).

## Context
Kits pull template versions with `make update`, run by hand from the engine. Nothing tells a project that a new version exists, so projects drift apart: Flutter versions had drifted between apps until ADR 0024 pinned one. The owner wants the engine to stay the single source of truth for versions without the engine writing into app repositories.

## Decision
- Every kit ships `.github/workflows/kit-update.yml` (template-owned, copied verbatim). It runs weekly (Mondays 05:23 UTC) and on manual runs.
- Each run reads `_src_path` and `_commit` from `.copier-answers.yml` (only `https://github.com/` sources) and finds the engine's newest `vX.Y.Z` tag with `git ls-remote`. If the kit is at or ahead of it, or a `kit-update/<tag>` branch already exists (PR open, or closed to skip the version), the run ends; that path costs about a minute.
- When the kit is behind, the run clones the engine at that tag, installs its hash-pinned Copier and runs `tools/update_kit.py`: the dry run in a throwaway clone first, then the update. It never passes `--trust`, so a template with tasks, migrations or extensions is refused.
- It stops without changes, fails the run and writes the report to the job summary when files would be deleted, when the update fails, or when the update changes a file in `.github/workflows/` (GitHub does not let Actions push workflow changes). Those updates are done by hand with `make update`.
- Otherwise it pushes `kit-update/<tag>` and opens a PR with the report, the threat-model notice when capability standards change, a link to the engine changelog and a checklist. Conflicts make it a draft.
- The PR is unlabelled. PRs opened with the workflow token start no other workflows, so it costs no CI minutes until a person pushes a commit or adds the `milestone` label.

## Alternatives
- **Engine pushes PRs into apps:** needs a token with write access to every app repository stored in the engine; rejected.
- **Renovate or a GitHub App:** more setup and another service with write access, for one owner with a few repositories.
- **Only `make update-all` by hand:** no signal that an update exists.
- **Daily check:** more minutes for releases that come every few days at most.

## Consequences
- Central control stays pull-based: an engine tag is the release, and each app reviews and tests it in its own PR. It only helps if engine releases are tagged.
- Cost: about one billed minute per repository per week, a few more in a week with an update.
- Each repository must enable "Allow GitHub Actions to create and approve pull requests" (Settings > Actions > General) once, or PR creation fails visibly.
- Existing kits get the workflow with a manual `make update` (it is a new workflow file). Every later engine change to the workflow also needs a manual update; the run says so.
- The PR is opened by `github-actions[bot]`; the secret scan and full check run once someone pushes to it. Its content comes from a tagged engine version, which the engine's own secret scan covered.
