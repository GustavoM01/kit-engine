# Security baseline (release blocker)

Target checklist: **OWASP MASVS** (L1 + resilience items that apply to an offline app).

## Permissions (budget: zero)
- Release-only manifest overlay `android/app/src/release/AndroidManifest.xml` removes INTERNET, network/Wi-Fi state, camera, storage, media, location, biometric permissions with `tools:node="remove"`; sets `allowBackup=false`, `fullBackupContent=false`, `usesCleartextTraffic=false`. Debug keeps INTERNET for hot reload only.
- `tool/check_android_permissions.sh`: `aapt2 dump permissions` on the release APK; fails on anything not matching `config/android-permissions.allowlist` (only the AndroidX app-scoped dynamic receiver permission).
- `tool/check_ios_privacy.sh`: fails if `Info.plist` has any `NS*UsageDescription`, `NSAllowsArbitraryLoads` or `NSExceptionDomains`.
- Both run in `make security` and CI.

## Cryptography and keys
- Ed25519 key pair per member install; seed in Keychain (`first_unlock_this_device`) / Android Keystore-backed storage. Never exported or backed up.
- 32-byte random group key per household, secure storage only.
- Sync files: XChaCha20-Poly1305, household id as AAD. Events signed over canonical JSON.
- Invites: Argon2id from a random 6-word passphrase, spoken in person.
- `Random.secure()` only.
- Known limits (document in ADR 0004): no forward secrecy; removal requires key rotation; an unlocked stolen phone acts as its owner.

## Input handling
- Every byte from a sync/invite file is untrusted: size limit before reading, strict JSON typing, value objects validate all fields, max event count, unknown versions rejected.
- One malformed event rejects the whole bundle; a valid-but-unauthorized event is skipped individually.

## Data
- Event log in app-private storage; OS sandbox + device encryption.
- No logging of personal data (`avoid_print` as error + semgrep rule). Error messages are codes.
- Data inventory in `docs/data-inventory.md` (Phase 1): what is stored, retention, export (sync file), deletion (uninstall; synced copies remain on others' phones).

## Supply chain and CI
- `pubspec.lock` committed; CI uses `flutter pub get --enforce-lockfile`.
- osv-scanner on the lockfile; Dependabot (pub + github-actions) weekly; SBOM (SPDX) artifact.
- GitHub Actions pinned by full commit SHA; workflow `permissions: contents: read`; `persist-credentials: false`; `pull_request` only (never `pull_request_target`).
- gitleaks in pre-commit and CI. Semgrep with local rules (`.semgrep.yml`, metrics off): no network clients, no certificate bypass, no `Random()`, no logging.
- Signing keys never in the repo; `.gitignore` covers keystores, `key.properties`, provisioning profiles.

## Process
- `docs/threat-model.md` kept current (STRIDE).
- `SECURITY.md`: private vulnerability reporting.
- PR template with a security impact section (permissions, network, dependencies, crypto/storage, logging).
