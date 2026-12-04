# Implementation plan

Each phase ends with `make check` green in CI and its boxes ticked. Tasks are small PRs.

## Phase 0: Confirm decisions
- [ ] Review proposed ADRs 0001-0005; accept, amend or supersede. Pin Flutter stable version.
- [ ] Confirm app id / org (placeholder `io.github.<owner>.chore_tracker`).
**AC:** `DECISIONS.md` lists only Accepted ADRs; open questions in `docs/open-questions.md` resolved or deferred explicitly.

## Phase 1: Foundation (no features)
- [ ] `flutter create` (android, ios), committed; `pubspec.lock` committed.
- [ ] Makefile verbs (see CLAUDE.md); `analysis_options.yaml` strict.
- [ ] Release manifest overlay + permission allowlist + `tool/check_android_permissions.sh` + `tool/check_ios_privacy.sh`.
- [ ] Architecture test (with a self-test proving it catches violations).
- [ ] CI workflow, dependabot, pre-commit, `.semgrep.yml`, SBOM.
- [ ] `SECURITY.md`, PR template, `docs/data-inventory.md`, `.gitignore` for secrets.
**AC:** CI green on an empty app; adding `INTERNET` to the main manifest of a test branch makes CI fail; a domain file importing Flutter makes `make arch` fail.

## Phase 2: Domain + local use (R1, R4-R7, R9-R11, R14)
- [ ] Ids, value objects, events, `Household` replay + rules, with unit tests (order independence, concurrent assignment tie-break, duplicates, non-member, self-award, archived chore, id validation).
- [ ] Ports + in-memory fakes; use cases: CreateHousehold, CreateChore, AssignChore, CompleteChore, AwardPoints, ArchiveChore, GetHousehold.
- [ ] Adapters: file event store, secure identity, Ed25519 signer, clock, ids.
- [ ] UI: create household, chores, points, history. Widget smoke test.
**AC:** a single phone can run a household offline; all R-items of this phase pass their AC; zero permissions still enforced.

## Phase 3: Sync by file exchange (R12, R13)
- [ ] Encrypted bundle codec (+ tests: tamper, wrong key, oversize, malformed, foreign household).
- [ ] Import use case with per-event verification and forged-root protection (+ two-device convergence test with fakes).
- [ ] Share-sheet transport (send) and document-picker transport (receive).
**AC:** two devices of the same member converge after exchanging files in both directions; manual test on one Android + one iOS device recorded in the PR.

## Phase 4: Members (R2)
- [ ] Join request file; accept request -> `MemberJoined`; invite file with Argon2id passphrase; import invite.
- [ ] UI flows for join/invite; passphrase display and entry; attempt limiting.
- [ ] Threat model updated.
**AC:** two different people's phones form a household and sync; wrong passphrase fails safely.

## Phase 5: Household life (R3, R8)
- [ ] Recurring chores and due status.
- [ ] Remove member + group key rotation.
- [ ] "Open with Chores" for `.chores` files (Android intent filter / iOS document type) without new permissions.

## Phase 6: Release readiness
- [ ] MASVS checklist pass; accessibility pass (N4); performance check (N5).
- [ ] App icons, store listing text, privacy statement ("collects no data").
- [ ] Release build reproducible from `make`; signing documented (keys stay outside the repo).
