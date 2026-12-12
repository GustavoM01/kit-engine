# Standards source

The standards every kit must carry. Templates in `base`, `nature/*`, `stack/*` and `capability/*` are built from this file (and were first extracted from one real project's hand-written kit). When a standard is fully covered by templates, keep it here anyway: this is the checklist reviewers use; [standards-coverage.md](standards-coverage.md) maps each item to its template.

## Non-negotiable principles
1. **Tools over tokens.** Generation, upgrades, linting, architecture checks and security scans are deterministic commands (task runner + CI). Generated projects must be fully usable with no AI. AI support files (CLAUDE.md, skills, hooks) are an optional layer.
2. **Secure by default.** Every project ships with the security baseline below.
3. **DDD + Ports & Adapters** for all code, enforced by automated architecture tests.
4. **Composition over copy-paste.** Shared `base` layer plus one layer per project type.
5. **Upgradable.** Projects can pull later template improvements deterministically without clobbering their own work.
6. **Tested like software.** Every template is generated and verified in CI.
7. **Simplest thing that works.** Add a variant only for a concrete need.

## Architecture rules (DDD + Ports & Adapters)
- **Layers and dependency rule (inward only):** `domain` <- `application` <- `adapters` <- `bootstrap` (composition root). Domain imports nothing from outer layers or frameworks.
- **Domain:** entities, value objects, aggregates (with invariants), domain services, domain events. Pure, no I/O, no framework or ORM types, fully unit-tested.
- **Application:** use cases (one class/function per use case), inbound ports and outbound ports (repositories, clock, id generator, notifier, external APIs). Owns transactions and authorization checks. Interfaces defined in this layer.
- **Adapters:** inbound (HTTP, CLI, UI, queue consumers) translate and validate input at the boundary; outbound (database, filesystem, third-party clients) implement outbound ports. No business rules.
- **Bootstrap:** the only place that wires concrete adapters to ports. Config and secrets are read here and passed in.
- **Bounded contexts:** one folder per context with its own layers; contexts talk through explicit interfaces or events.
- **Ubiquitous language:** `docs/glossary.md` per project; domain terms used in code names.
- **Enforcement:** architecture test or import-boundary rule per language (import-linter, dependency-cruiser / ESLint boundaries, ArchUnit) in CI; in-memory fakes for every outbound port.
- **Light form for research/data:** pure transformations = domain; pipelines = application; data sources/sinks = ports; notebooks, CLIs and reports = thin adapters.

## Security baseline
- **Secrets:** `.gitignore` for secrets, `.env.example` with fake values only, secret scanning in pre-commit and CI.
- **Supply chain:** lockfiles committed; dependency audit in CI; automated dependency updates; SBOM; CI actions/images pinned by digest or SHA; new dependencies justified in the PR.
- **CI hardening:** least-privilege tokens (read-only by default); no secrets to fork PRs; SAST (Semgrep or CodeQL); containers non-root, read-only filesystem, no extra capabilities, vulnerability scan.
- **Application:** input validation at every inbound adapter; parameterized queries only; authentication and authorization designed in (deny by default); secure headers, rate limiting and size limits for network services; no sensitive data in logs; TLS everywhere.
- **Mobile:** secure storage for tokens, no embedded third-party keys, certificate validation never disabled; OWASP MASVS. **Web/backend:** OWASP ASVS level 2.
- **Cryptography:** standard algorithms only; widely reviewed native libraries preferred over pure-language implementations; "audited" only with a cited public report; every algorithm tested against published test vectors.
- **Process:** `docs/threat-model.md` (STRIDE, filled at project start), ADR folder, `SECURITY.md`, PR template with a security impact section.
- **Data:** document personal data stored, retention, export and deletion.
- **Exposure:** deployment files bind to private interfaces by default; nothing public unless chosen and recorded as an ADR.

## Developer experience
- One task runner with the same verbs everywhere: `setup`, `lint`, `typecheck`, `test`, `arch`, `security`, `check` (runs all), `run`. `check` is what CI runs. The full check runs on milestone PRs (label `milestone`) and manual runs only, to stay within hosted-minute limits; a short secret scan runs on every PR; every PR passes `check` locally first. Docs-only and small style or wording changes are grouped into one batch PR instead of one PR each.
- Before release, test builds install on a real device without a cable and update in place (mobile: Wireless debugging, debug signing key); signing and pairing keys stay on the developer's computer.
- Changes after the first plan are sized (small, feature, large); a feature or larger gets its requirement with acceptance criteria and a check of architecture, threat model and data inventory before code.
- Apps: a deterministic trace check in `check` fails when a requirement is missing from the plan or, once its phase is closed, from the tests.
- Independent review before merge of every PR that closes a phase, prepares a release or changes security-relevant behaviour: a reader who did not write the change (a person or a fresh agent session); findings fixed or recorded; security-baseline findings never deferred.
- README explains the layers, the commands and how to pull template updates.

## Optional AI layer
Short `CLAUDE.md` (commands, architecture rules, security rules), a few skills (`spec-to-pr`, `security-review`, `release-checklist`), settings with permission denies for secrets and deploy commands, and a hook that blocks secrets. Its absence must not change how the project builds or runs.

## Type catalog notes
| Type | Notes |
|---|---|
| backend | domain, application, adapters, composition root |
| web | same layering, thin UI adapters |
| mobile | local-first by default; domain logic pure; storage and network as adapters |
| research | question, protocol, source log, citation and notes structure, reproducible outputs |
| data | pipelines as use cases, sources/sinks as ports, notebooks as thin adapters; raw data immutable |
