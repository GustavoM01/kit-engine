# Standards coverage

Where each item of [standards-source.md](standards-source.md) lives in the templates (paths are kit paths under `template/`). Reviewers check this table when a template changes. "app" = `nature: app`, "flutter" = `stack: flutter`, "python-desktop" = `stack: python-desktop`.

## Principles

| Standard | Template |
|---|---|
| Tools over tokens; usable with no AI; AI layer optional | `docs/standards/base.md` (Principles), `docs/standards/hard-rules.md` 1, `AGENTS.md` |
| Secure by default | `docs/standards/base.md` (Security baseline), hard rule 2 |
| DDD + Ports & Adapters, enforced | `docs/standards/base.md` (Architecture), hard rule 4, `docs/standards/nature-app.md`, `docs/standards/stack-flutter.md` (Layer rules) |
| Composition over copy-paste | Engine: one template, layers by file (ADR 0002) |
| Upgradable | `docs/standards/base.md` (Template updates), `README.md` (Template updates), engine ADR 0008 |
| Tested like software | Engine: `make verify`, CI |
| Simplest thing that works | `docs/standards/base.md` (Principles), hard rule 7 |

## Architecture rules

| Standard | Template |
|---|---|
| Layers and inward dependency rule | `docs/standards/base.md`; flutter: `docs/standards/stack-flutter.md` (Layer rules); kotlin-android: `docs/standards/stack-kotlin-android.md` (Layer rules); python-desktop: `docs/standards/stack-python-desktop.md` (Layer rules) |
| Domain, application, adapters, bootstrap responsibilities | `docs/standards/base.md`; app: `docs/standards/nature-app.md` |
| Bounded contexts | `docs/standards/base.md`; app: `nature-app.md`, `docs/architecture.md` slot |
| Ubiquitous language, `docs/glossary.md` | `docs/standards/base.md`, `docs/glossary.md` slot |
| Architecture test + fakes for every outbound port | `docs/standards/base.md`; flutter: `stack-flutter.md`; kotlin-android: `stack-kotlin-android.md`; `docs/plan.md` Phase 1 |
| Light form for research/data | `docs/standards/base.md` (Architecture) |

## Security baseline

| Standard | Template |
|---|---|
| Secrets: `.gitignore`, `.env.example` fake values, secret scanning | `docs/standards/base.md` (Secrets), hard rule 3, `docs/plan.md` Phase 1, `.claude/settings.json` denies |
| Supply chain: lockfiles, audit, automated updates, SBOM, pinned actions/images, justified deps | `docs/standards/base.md` (Supply chain), `docs/adr/0001-dependencies.md`; flutter: `stack-flutter.md` (Supply chain and CI); kotlin-android: `stack-kotlin-android.md` (Supply chain and CI); python-desktop: `stack-python-desktop.md` (Supply chain and CI) |
| CI hardening: least privilege, no secrets to forks, SAST, hardened containers | `docs/standards/base.md` (CI hardening) |
| Application: input validation, parameterized queries, authn/authz deny by default, headers/rate/size limits, no sensitive logs, TLS | app: `docs/standards/nature-app.md` (Application security baseline); capabilities `backend-own`, `auth-oidc`, `sync-server` |
| Mobile: secure storage for tokens, no embedded third-party keys, certificate validation, MASVS | app: `nature-app.md`; flutter: `stack-flutter.md` (MASVS items); kotlin-android: `stack-kotlin-android.md` (MASVS items); `capability-auth-*` |
| Desktop: applicable ASVS L2 items (credential store, no dangerous functions, no listening sockets, run-time code loading) | app: `nature-app.md`; python-desktop: `stack-python-desktop.md` (Desktop security items) |
| Web/backend: ASVS L2 | app: `nature-app.md`; `capability-backend-own.md`, `capability-auth-oidc.md` |
| Cryptography: standard algorithms, reviewed native libraries, "audited" only with a cited report, published test vectors | `docs/standards/base.md` (Cryptography); flutter: `stack-flutter.md` (MASVS items); kotlin-android: `stack-kotlin-android.md` (MASVS items); python-desktop: `stack-python-desktop.md`; `capability-data-special.md` |
| Process: threat model, ADRs, `SECURITY.md`, PR template with security impact | `docs/standards/base.md` (Process), `docs/threat-model.md` slot, `docs/adr/template.md`, `SECURITY.md`, `.github/pull_request_template.md` |
| Data: personal data, retention, export, deletion | `docs/standards/base.md` (Data), `docs/data-inventory.md` slot; `capability-data-personal.md`, `capability-data-special.md`, `docs/dpia.md` |
| External data collection: sources' terms, rate limits, untrusted content, provenance (added for a real project; extends the source standards) | `capability-collection-external.md`, `docs/adr/0450-data-sources.md` |
| Vendor and hosting facts checked, not assumed: plan includes the controls relied on, exact named region, encryption verified at open, DPIA signed by the owner before the first release, source identification (added for a real project, ADR 0028, 0029) | `capability-backend-baas.md`, `capability-backend-own.md`, `capability-data-special.md`, `capability-collection-external.md`; flutter: `stack-flutter.md`; `docs/standards/base.md` (Supply chain) |
| Exposure: private interfaces by default, public only via ADR | `docs/standards/base.md` (Exposure), `capability-backend-own.md` |

## Developer experience

| Standard | Template |
|---|---|
| Same task-runner verbs everywhere; `check` = CI | `AGENTS.md` (Commands), `docs/standards/base.md`; flutter: `stack-flutter.md` (Make verbs); kotlin-android: `stack-kotlin-android.md` (Make verbs); python-desktop: `stack-python-desktop.md` (Make verbs) |
| Full CI only on milestone PRs and manual runs; secret scan on every PR | `docs/standards/base.md` (CI usage), `AGENTS.md` (Working rules), `docs/plan.md` Phase 1, `docs/kickoff-prompt.md` |
| Small docs and style changes grouped into one batch PR | `docs/standards/base.md` (Grouped PRs), `AGENTS.md` (Working rules, Changes after the first plan), `docs/plan.md` intro, `docs/kickoff-prompt.md` |
| Weekly pull-based kit update check opening a reviewed PR; the only scheduled workflow | `.github/workflows/kit-update.yml` (template-owned), `docs/standards/base.md` (CI usage), `AGENTS.md` |
| Debug builds on a real device without a cable; device keys stay local; no uninstall on update; agent-driven installs build merged code only | flutter: `stack-flutter.md`; kotlin-android: `stack-kotlin-android.md` (Test builds on a phone over Wi-Fi), `.claude/settings.json` |
| Sized change flow; requirement and design check before code | `AGENTS.md` (Changes after the first plan); app: `docs/standards/nature-app.md` (Requirements format) |
| Requirement trace check (`make trace`) | app: `docs/standards/nature-app.md` (Requirement trace), `AGENTS.md` (Commands), stack standards (Make verbs), `docs/plan.md` Phase 1 |
| Independent review of phase-closing, release and security-relevant PRs | `docs/standards/base.md` (Milestone review), `AGENTS.md` (Working rules), `.github/pull_request_template.md` (Review) |
| README explains layers, commands, template updates | `README.md` |

## Optional AI layer

| Standard | Template |
|---|---|
| Short agent rules file | `AGENTS.md` (agent-neutral, ADR 0006), `CLAUDE.md` pointer |
| Settings denying secrets, remote shells and deploy commands | `.claude/settings.json` (flutter, kotlin-android and python-desktop add release commands) |
| Secret-blocking hook | `.claude/hooks/block-secrets.sh`, wired in `.claude/settings.json` (ADR 0016) |
| Skills (`spec-to-pr`, `security-review`, `release-checklist`) | Not yet: add when a project needs them (simplest thing that works) |
| Absence must not change build/run | Hard rule 1; kits are docs only (ADR 0005) |

## Type catalog

| Type | Template |
|---|---|
| mobile (local-first default, pure domain, storage/network as adapters) | app + flutter or kotlin-android (Android only); `capability-backend-none.md` is the default backend |
| desktop (pure domain, UI toolkit, storage and network as adapters) | app + python-desktop |
| backend, web, research, data | Not in the catalog yet (kit engine plan, Phase 4) |
