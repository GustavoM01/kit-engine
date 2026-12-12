# Updating kits

Kits pull template improvements with `copier update`, through the engine's `make` verbs. Template-owned files (marked at the top) are regenerated; project-owned files are never overwritten (ADR 0003, 0008, 0010).

## Before you start

- The kit is a git repository with no uncommitted changes.
- The engine has the new version tagged (`git tag vX.Y.Z` on `main`, listed in `CHANGELOG.md`).
- Run the commands from the engine repository, after `make setup`.

## One kit

```sh
make update-check DEST=../my-kit      # report only; the kit is untouched
make update DEST=../my-kit            # same report, then the update
```

The report lists every file the update would `create`, `modify` or `DELETE`, any merge conflicts, and the template versions (`v0.1.0 -> v0.2.0`).

- **Deletions:** if anything would be deleted, `make update` prints a warning and stops until you type `yes`. Files are deleted when an answer changed (for example `sync` from `file_exchange` to `none` removes the sync standards and the sync ADR) or when the template removed them. Customized text in deleted files stays in git history. `YES=1` confirms without the prompt.
- **Threat model:** when a `docs/standards/capability-*.md` file changes, the report says to review `docs/threat-model.md`. Copy any new suggested rows into it.
- **Conflicts:** only possible in template-owned files edited by hand (which the rules forbid). Resolve the markers, then move the project-specific part to `docs/project-rules.md`.

After updating: review `git diff`, run `make kit-check DEST=../my-kit`, commit.

### Options

| Variable | Effect |
|---|---|
| `VERSION=v0.2.0` | update to that tag instead of the latest |
| `YES=1` | confirm deletions without the prompt |

To change an answer, run `python tools/update_kit.py ../my-kit --data sync=none` (repeat `--data` as needed); the same report and deletion stop apply. Never edit `.copier-answers.yml` by hand.

## Weekly check in each kit

Every kit has `.github/workflows/kit-update.yml` (ADR 0027). Once a week it compares the kit's `_commit` with the engine's latest tag and, when the kit is behind, runs the same update as `make update` and opens a PR on branch `kit-update/<tag>`. It does nothing and fails the run, with the report in the job summary, when the update would delete files, changes a workflow file, or fails: update those kits by hand as above. Close a PR and keep its branch to skip that version. Each repository must allow GitHub Actions to create pull requests (Settings > Actions > General). Start it any time from the Actions tab (Run workflow).

## Many kits

List kit folders in a file, one per line (`#` comments allowed, relative paths are relative to the file):

```text
../chore-tracker
~/work/another-kit
```

```sh
make update-all KITS=kits.txt
```

Each kit gets the report, then the update. Kits whose update would delete files are skipped and listed in the summary; update them one by one with `make update`, or pass `YES=1`. The command exits non-zero if any kit was skipped or failed.

## What never changes on update

Project-owned files: `README.md`, `DECISIONS.md`, `docs/brief.md`, `docs/project-rules.md`, `docs/plan.md`, `docs/requirements.md`, `docs/architecture.md`, `docs/glossary.md`, `docs/open-questions.md`, `docs/threat-model.md`, `docs/data-inventory.md`, `docs/dpia.md`, `docs/overview.md`, `docs/backlog.md`, `docs/look-and-design.md` and the ADRs in `docs/adr/` (except `template.md`). They also do not receive new template guidance: compare with a fresh kit (`make new`) if you want it. A deleted project-owned file comes back on the next update; write "Not applicable" instead of deleting it.

## Releasing a template version (engine maintainers)

1. Merge the changes; `make verify` green on `main`.
2. Move the "Unreleased" entries in `CHANGELOG.md` under the new version, flagging capability-standard changes and removed files.
3. Tag `main` (`git tag vX.Y.Z && git push origin vX.Y.Z`) or publish a GitHub release with that tag.
