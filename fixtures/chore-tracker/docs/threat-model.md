# Threat model (STRIDE)

**Scope:** the app on a phone, sync files in transit, the event log at rest. No server exists.

**Assets:** group key, member private keys, household data (names, chores, points, history).

**Actors:** members (trusted to act as themselves, not to forge others), outsiders who obtain a sync file, a thief with a phone, a malicious or compromised dependency.

| STRIDE | Threat | Mitigation | Status |
|---|---|---|---|
| Spoofing | Outsider crafts events as a member | Ed25519 signatures verified with the key from the replayed member list | Planned |
| Spoofing | Forged `HouseholdCreated` that sorts first and takes over | Founding event accepted only on first import | Planned (Phase 3) |
| Tampering | Sync file modified in transit | AEAD (XChaCha20-Poly1305) + per-event signatures; a bad bundle is rejected whole | Planned |
| Tampering | Member backdates/raises Lamport clock to win a conflict | Attributable via signature; visible in history | Accepted |
| Repudiation | Member denies completing a chore | Signed, append-only history | Planned |
| Info disclosure | Sync file shared to wrong app or person | Encrypted with group key; file name has no personal data | Planned |
| Info disclosure | Invite intercepted | Passphrase spoken in person, Argon2id | Planned (Phase 4) |
| Info disclosure | Logs leak names | No logging (lint `avoid_print` + semgrep `no-logging`); error messages are codes | Planned |
| Info disclosure | Backups copy data/keys off-device | `allowBackup=false`; Keychain `ThisDeviceOnly` | Planned |
| Info disclosure | App or dependency exfiltrates data | No `INTERNET` permission in release, enforced in CI; semgrep bans network APIs | Planned |
| DoS | Huge or malformed file | 5 MB limit before reading; strict JSON parsing; 50k event cap | Planned |
| DoS | Path traversal via household id in file name | Ids validated `[A-Za-z0-9_-]{8,64}` in the domain | Planned |
| Elevation | Non-member or removed member writes events | Membership rule in `Household.check`; key rotation on removal | Planned (Phase 2, rotation Phase 5) |
| Elevation | Dependency update adds a permission | `make permissions` in CI with empty allowlist | Planned |

Review this file whenever sync, crypto, storage or permissions change (PR template checkbox).
