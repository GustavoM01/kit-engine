# 0004: Cryptography and key management

**Status:** Proposed (confirm in Phase 0)

## Decision
| What | How |
|---|---|
| Member identity | Ed25519 key pair generated on first launch. Seed stored in `flutter_secure_storage` (iOS Keychain `first_unlock_this_device`, Android Keystore-backed). Never exported. |
| Event authenticity | Each event is signed over its canonical JSON. On import, each new event is verified with the author's key **as known at that point of the replay**. |
| Household confidentiality | 32-byte random group key per household, in secure storage. Sync files are XChaCha20-Poly1305 encrypted; the household id is bound as AAD. |
| Founding event | `HouseholdCreated` carries the founder's key (self-signed) and is accepted only when a device has no events yet for that household (first import = invite). |
| Invite (Phase 4) | Group key travels only inside an invite encrypted with an Argon2id-derived key from a spoken passphrase. |
| Data at rest | App-private storage, protected by OS sandbox and device encryption. Backups disabled (`allowBackup=false`). |
| Randomness | `Random.secure()` only (semgrep rule `insecure-random`). |

Library: `cryptography` (pure Dart, audited algorithms, no native code).

## Not covered (accepted until Phase 5)
- **Removing a member** does not revoke their copy of the group key. Removal = rotate the group key and re-invite the others (Phase 5).
- A stolen unlocked phone can act as its owner.
- No forward secrecy for sync files.
