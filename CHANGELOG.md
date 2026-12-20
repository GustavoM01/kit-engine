# Changelog

Template versions are git tags (`vMAJOR.MINOR.PATCH`). `copier update` moves a kit to the latest tag. Each entry says what changes in generated kits, and flags changes to capability standards (review `docs/threat-model.md`) and removed files.

- **MAJOR:** a kit needs manual work after updating (renamed or removed files, changed slot names).
- **MINOR:** new layers, options or standards content; updates apply cleanly.
- **PATCH:** wording and fixes.

## Unreleased

- Special-category data (`capability-data-special.md`): the owner's sign-off on the DPIA moves from "before Phase 1" to a pre-release check: before any build goes to someone other than the owner and before any other person's special-category data is stored or sent. The DPIA is still drafted before Phase 1, and an agent still never signs it. Until it is signed, only the owner's own or made-up data is used. Capability change: review `docs/threat-model.md`. Existing projects: keep the unsigned DPIA in `docs/open-questions.md` and add the sign-off to the release phase of `docs/plan.md` (ADR 0029).

## v0.13.0

- Five rules from the HeyB review (ADR 0028). Capability changes: review `docs/threat-model.md`.
  - Special-category data (`capability-data-special.md`): the encrypted store is checked at every open and the app refuses to open a plain one, with a test; the owner signs the DPIA (name, date) before Phase 1 and after every change, and an agent never signs it. Two new threat rows.
  - Vendor backend (`capability-backend-baas.md`): the vendor ADR names the plan and confirms it includes what the threat model relies on (audit logs, backups); a missing feature is paid for or recorded as an accepted risk. A free plan stays allowed, with its gaps written down and an upgrade trigger named. The region is an exact one, never a general area such as "Europe"; also in `capability-backend-own.md`.
  - External data (`capability-collection-external.md`): the source register records the identification each source asks for (user agent format, contact email, registration); the contact address comes from the owner.
  - Every kit (`docs/standards/base.md` Supply chain): no deprecated or end-of-life dependency. Flutter (`stack-flutter.md`): encrypted databases use `sqlite3` 3.x with an encrypting build, not `sqlcipher_flutter_libs`.
  - Existing projects: replace `sqlcipher_flutter_libs` where used, name region and plan in ADR 0150, add identification to ADR 0450, get the DPIA signed. New slot guidance in `docs/dpia.md` and ADRs 0150 and 0450 reaches new kits only.

## v0.12.0

- New in every kit: `.github/workflows/kit-update.yml` (template-owned), a weekly check that compares the kit with the engine's latest release tag and, when behind, runs the safe update (dry run first; stops on deletions and on workflow changes) and opens a PR with the report, the threat-model notice and a changelog link. About a minute of CI a week; the only scheduled workflow (`docs/standards/base.md` CI usage, `AGENTS.md`). Existing projects: this update is done by hand with `make update` (it adds a workflow file); then enable "Allow GitHub Actions to create and approve pull requests" in the repository settings (ADR 0027).

## v0.11.0

- Grouped PRs: docs-only changes and small fixes, wording or style tweaks that need neither the `milestone` label nor an independent review go on one batch branch and one PR, opened once at about 300 lines or ten changes, before the phase-closing PR, or when the owner asks (`docs/standards/base.md` Grouped PRs, `AGENTS.md`, kickoff prompt; new kits also in `docs/plan.md`). No workflow changes; the secret scan still runs on every PR. No setup needed in existing projects (ADR 0026).
- CI usage: the full check starts once when the `milestone` label is added, and on manual runs; pushes to a labelled PR (including Dependabot rebases) no longer re-run it, so agents re-run it once after the last push with `gh workflow run ci.yml --ref <branch>`. The secret scan moves to its own workflow on every PR. Windows and macOS jobs run only for the `release` label and manual runs; desktop kits run milestone checks on Linux with GUI tests offscreen (`docs/standards/base.md` CI usage, `AGENTS.md`, `stack-python-desktop.md`). Existing projects change their workflows in their kit-update PR; beasy, Parapam, LearnApp, Cosmo and Sia already did (ADR 0025).
- Flutter: every Flutter kit now uses one Flutter version set by the engine, Flutter 3.50.3 (Dart 3.14.3) (`docs/standards/stack-flutter.md` Toolchain; new kits also in ADR 0100). Pin it exactly in `pubspec.yaml`; CI and `make setup` read it from there. Existing projects on another version upgrade in their kit-update PR: pubspec, `pubspec.lock`, CI pins and checksums, ADR 0100 (ADR 0024).

## v0.10.0

- New crypto rules for every kit that uses cryptography (`docs/standards/base.md` Cryptography): standard algorithms only; a widely reviewed native library (libsodium, platform APIs, OpenSSL/BoringSSL) is preferred over a pure-language implementation, which needs an ADR stating the risk; a library is called "audited" only with a cited public audit report; every algorithm is tested in CI against its published test vectors. Stack standards name the preferred libraries (Flutter: `sodium_libs` over the pure-Dart `cryptography` package). Capability change: `capability-data-special.md` allows no exception for special-category data and adds a threat row; review `docs/threat-model.md`. Existing projects check their dependencies ADR for "audited" claims and add vector tests in their next milestone PR (ADR 0023).

## v0.9.0

- Independent review before merge of every PR that closes a phase, prepares a release or changes permissions, crypto, authentication, personal-data storage or external services: a fresh session that did not write the change reviews everything merged since the previous phase closed; findings are fixed or listed in the PR, and security-baseline findings are never deferred (`docs/standards/base.md` Milestone review, `AGENTS.md`, new Review section in `.github/pull_request_template.md`). No setup needed in existing projects (ADR 0020).
- Changes after the first plan are sized before code: small changes go straight to a PR (a bug fix starts with a failing test); a feature first gets its requirement with acceptance criteria, a check of architecture, threat model, data inventory and glossary, and a plan task, in the same PR as the code; a large change is a new plan phase in a docs-only PR first. Requirement ids are never reused (`AGENTS.md` Changes after the first plan; apps: `docs/standards/nature-app.md`). No setup needed in existing projects (ADR 0021).
- Apps: new verb `make trace`, part of `make check`: a small project script fails when a requirement id is missing from `docs/plan.md`, when the plan names an id that is not defined, or when a closed phase has a requirement with no test naming it; `Trace: manual` exempts requirements that only a manual check can prove (`docs/standards/nature-app.md` Requirement trace, `AGENTS.md` Commands, stack standards Make verbs; new kits also in `docs/plan.md` Phase 1). Existing projects write the script, add the verb and put requirement ids in test names in their next milestone PR (ADR 0022).

## v0.8.0

- Flutter and Kotlin Android: `make phone` finds the paired phone by itself over mDNS (`PHONE` only when discovery fails), stops if `debug.keystore` is missing, never uninstalls, may call a PowerShell script on Windows, and test installs no longer use `flutter run --release` or `flutter install`; pairing versus connect ports and the phone's Paired devices list for Flutter too; new rules for installs started by an agent on the build computer (pull, build, install merged code with locked dependencies; no code changes there; ask before each install) and for allowing Wireless debugging only on the owner's networks (`docs/standards/stack-flutter.md`, `docs/standards/stack-kotlin-android.md`). Existing projects update their `make phone` recipe (ADR 0019).

## v0.7.0

- Kotlin Android: test builds on a phone over Wi-Fi with Android Wireless debugging, PowerShell commands, new `make phone-pair` and `make phone` verbs, separate pairing and connect ports, checking the installed build and installing a CI APK; `versionCode` must only grow for local and CI builds; one debug keystore shared by local builds and CI, with a private backup (`docs/standards/stack-kotlin-android.md`); `.claude/settings.json` denies reading `adbkey`. Existing projects add the two verbs, the version-code rule and `adbkey`, `.phone.local` to `.gitignore` (ADR 0018).

## v0.6.0

- New living docs, project-owned and without CUSTOMIZE slots: `docs/overview.md` (what the project does, version, date, facts) and `docs/backlog.md` (ideas not built yet) in every kit, `docs/look-and-design.md` in app kits. `AGENTS.md` says when they are due (end of the first feature phase with a usable build, or when the owner asks), how to version them (`MAJOR.MINOR` plus a dated history row) and to publish each as one artifact that is republished on every update. New kits also get a plan-slot hint. Existing kits get the skeletons with `copier update`; files that already exist are not touched (ADR 0017).

## v0.5.0

- Flutter: test builds on a phone over Wi-Fi before release, signed with the debug key and installed in place with Android Wireless debugging, with PowerShell commands, new `make phone-pair` and `make phone` verbs, and rules for `debug.keystore`, the adb key and the phone address (`docs/standards/stack-flutter.md`); `.claude/settings.json` denies reading `adbkey`. Existing projects add the two verbs to their Makefile and `adbkey`, `.phone.local` to `.gitignore` (ADR 0015).
- New in every kit: `.claude/hooks/block-secrets.sh`, a Claude Code hook that blocks edits and commands containing a key or token, and denies for `ssh`, `scp`, `rsync` and `secrets/` (`.claude/settings.json`; ADR 0016). Template-owned: existing kits get it with `copier update`. Needs `bash` (on Windows, Git Bash).
- New: `stack/kotlin-android` for native Android apps in Kotlin and Jetpack Compose (`docs/standards/stack-kotlin-android.md`, ADR 0100, release-command denies). Existing kits are unchanged.
- CI speed (ADR 0014; no check removed): tools installed as pinned, checksum-verified binaries instead of compiled in CI; package and build downloads cached between runs (`docs/standards/base.md` CI usage, stack standards); Flutter permission audit builds the release APK for one CPU type (`docs/standards/stack-flutter.md`). Existing projects apply this in their own workflow and scripts.
- Automated dependency updates are monthly instead of weekly, because each update PR costs a full milestone run (`docs/standards/base.md` CI usage, stack standards; new kits also in `docs/adr/0001-dependencies.md`). Existing projects: change the interval in `.github/dependabot.yml` and supersede the weekly clause of ADR 0001 (ADR 0013).

## v0.4.0

- CI usage: a separate secret-scan job runs on every PR; the full check stays on milestone PRs and manual runs (`docs/standards/base.md` CI usage, `AGENTS.md`, kickoff prompt; new kits also in `docs/plan.md`). After updating, add the secret-scan job to the project's workflow (ADR 0012).

## v0.3.0

- CI usage: kits now tell projects to run CI only on PRs labelled `milestone` and on manual runs (`docs/standards/base.md` CI usage, `AGENTS.md`, kickoff prompt, stack standards; new kits also in `docs/plan.md`). No security check removed. After updating an existing project, change its workflow triggers once to match. Engine CI follows the same rule (ADR 0011).

## v0.2.0

- New: `app_kind: desktop` and `stack/python-desktop` (standards file, ADR 0100, release-command denies).
- `docs/standards/nature-app.md`: names the desktop security baseline (applicable ASVS level 2 items). No rule removed.
- New capability `data_collection: external` (`docs/standards/capability-collection-external.md`, ADR 0450 source register). Default `none`: existing kits are unchanged.
- `capability-backend-none.md`: with external data collection, network code is allowed only in collection adapters to registered hosts; unchanged otherwise.
- Engine: `make update-check`, `make update`, `make update-all` (dry run in a throwaway clone, deletion stop, threat-model notice).

## v0.1.0

First release.

- Layers: `base`, `nature/app`, `stack/flutter`, capabilities (backend, auth, sync, offline-first, data sensitivity, permission budget).
- Agent-neutral kits: `AGENTS.md`, `CLAUDE.md` pointer, `.claude/settings.json`.
- Questionnaire with validators; `kit_check`; golden and filled-slot tests; CI.
