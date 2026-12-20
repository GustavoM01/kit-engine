# Decisions

Engine ADRs live in `docs/adr/`. Never edit an Accepted ADR; supersede it with a new one.

| # | Decision | Status |
|---|---|---|
| [0001](docs/adr/0001-copier.md) | Copier 9.19.1 as the engine; no `_tasks`, `_migrations`, `_jinja_extensions`, `--trust` | Accepted |
| [0002](docs/adr/0002-composition-by-file-ownership.md) | One template; layer in file names; one templated `_exclude` block per layer; no file in two layers | Accepted (amended) |
| [0003](docs/adr/0003-template-vs-project-owned.md) | Template-owned vs project-owned files; project-owned via `_skip_if_exists` | Accepted |
| [0004](docs/adr/0004-customize-slots.md) | CUSTOMIZE slots filled outside the engine; `kit_check` fails while any remain | Accepted |
| [0005](docs/adr/0005-docs-only-kits.md) | Kits are docs only (plus agent settings) | Accepted |
| [0006](docs/adr/0006-agent-neutral-kits.md) | Agent-neutral kits: `AGENTS.md` rules, `CLAUDE.md` pointer, `.claude/` always | Accepted |
| [0007](docs/adr/0007-adr-numbering.md) | Kit ADR ranges: 50 per layer/area below 1000, project ADRs from 1000 | Accepted |
| [0008](docs/adr/0008-kit-update-workflow.md) | Update workflow: dry-run report, deletion warning, threat-model notice, multi-kit script | Accepted |
| [0009](docs/adr/0009-toolchain-pins.md) | Python 3.13, hashed requirements, Python-only lint | Accepted |
| [0010](docs/adr/0010-update-dry-run-in-a-clone.md) | Update dry run runs the real update in a throwaway clone (amends 0008) | Accepted |
| [0011](docs/adr/0011-ci-on-milestone-prs.md) | CI runs only on PRs labelled `milestone` and on manual runs, in the engine and in kits | Accepted |
| [0012](docs/adr/0012-secret-scan-on-every-pr.md) | Secret scan runs on every PR; the full check stays on milestone PRs (amends 0011) | Accepted |
| [0013](docs/adr/0013-monthly-dependency-updates.md) | Automated dependency updates monthly, not weekly | Accepted |
| [0014](docs/adr/0014-faster-ci-runs.md) | Faster full CI runs: pinned tool binaries, cached downloads, one-ABI permission audit | Accepted |
| [0015](docs/adr/0015-wireless-debug-installs.md) | Flutter kits: pre-release test builds over Wi-Fi, signed with the debug key; keys stay local | Accepted |
| [0016](docs/adr/0016-secret-blocking-hook.md) | Every kit ships a Claude Code hook that blocks secrets in edits and commands | Accepted |
| [0017](docs/adr/0017-living-docs.md) | Every kit carries living docs (overview, idea backlog, look and design for apps), filled at a maturity point, versioned, published as artifacts | Accepted |
| [0018](docs/adr/0018-wireless-installs-kotlin-android.md) | Wi-Fi test builds, growing version codes and a backed-up shared debug key for native Android apps (extends 0015) | Accepted |
| [0019](docs/adr/0019-phone-discovery-agent-installs.md) | `make phone` finds the paired phone by mDNS, never uninstalls; agent-driven installs only pull, build and install merged code (extends 0015, 0018) | Accepted |
| [0020](docs/adr/0020-milestone-review.md) | Independent review (person or fresh agent session) of PRs that close a phase, prepare a release or change security-relevant behaviour | Accepted |
| [0021](docs/adr/0021-change-flow.md) | Changes after the first plan are sized (small, feature, large); features get requirement, design check and plan task before code | Accepted |
| [0022](docs/adr/0022-requirement-trace.md) | App kits define `make trace`: requirement ids checked against plan and tests by a project script, part of `make check` | Accepted |
| [0023](docs/adr/0023-reviewed-crypto-libraries.md) | Crypto: reviewed native libraries preferred, "audited" only with a cited report, published test vectors for every algorithm | Accepted |
| [0024](docs/adr/0024-one-flutter-version.md) | One Flutter/Dart version for every Flutter kit, set once in `copier.yml` and pinned exactly in each project's `pubspec.yaml` | Accepted |
| [0025](docs/adr/0025-ci-once-per-label.md) | Full check once when the `milestone` label is added (no re-run on push), secret scan in its own workflow; Windows/macOS jobs only for `release` label and manual runs (amends 0011, 0012) | Accepted |
| [0026](docs/adr/0026-grouped-small-prs.md) | Docs-only and small changes are grouped into one batch PR; workflow triggers unchanged, secret scan still on every PR | Accepted |
| [0027](docs/adr/0027-weekly-kit-update-check.md) | Every kit runs a weekly pull-based check that opens a `copier update` PR when the engine has a newer tag (amends 0005, 0008, 0011, 0025) | Accepted |
| [0028](docs/adr/0028-rules-from-heyb-review.md) | Five standing rules from the HeyB review: fail-closed encryption and no end-of-life dependencies, vendor plan matches the controls, exact named region, source identification in the register, owner-signed DPIA | Accepted |
| [0029](docs/adr/0029-dpia-sign-off-before-release.md) | The owner signs the DPIA before the first release, not before Phase 1; only the owner's own or made-up data until then (amends 0028) | Accepted |
