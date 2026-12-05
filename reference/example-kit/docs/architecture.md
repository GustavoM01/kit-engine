# Architecture

## Stack
Flutter (Dart 3, latest stable, pinned in CI). Android + iOS. Pure-Dart domain and application layers.

Candidate dependencies (confirm in ADR 0005, each must add no permission):
`cryptography` (Ed25519, XChaCha20-Poly1305, Argon2id), `flutter_secure_storage` (Keychain/Keystore), `path_provider`, `share_plus` (send), `file_selector` (receive). Dev: `flutter_test`, `flutter_lints`.

## Layout
```
lib/
  main.dart                     calls bootstrap only
  src/bootstrap/                composition root: wires adapters to ports, reads config
  src/household/                bounded context
    domain/                     ids, value objects, events, Household aggregate
    application/                use cases (inbound ports), ports.dart (outbound)
    adapters/inbound/ui/        screens + controller; parse input into value objects
    adapters/outbound/          event store, crypto, secure storage, transport, clock, ids
test/
  fakes/                        in-memory fake for EVERY outbound port
  domain/ application/          unit tests
  architecture/                 import-boundary test
tool/                           permission audit scripts
config/android-permissions.allowlist
```

## Layer rules (checked by `test/architecture`)
- **domain:** imports only its own domain and `dart:core/collection/math/typed_data`. No Flutter, no packages, no I/O.
- **application:** domain + application + pure `dart:` libs. Owns "transactions" (validate -> sign -> append) and authorization (via domain rules).
- **adapters:** may use Flutter and plugins; no business rules; never import bootstrap; no cross-context imports.
- **bootstrap:** only place that constructs concrete adapters.
- `always_use_package_imports` so the test can resolve every import.

## Domain model: signed event log
- Every change is an immutable event: `HouseholdCreated`, `MemberJoined`, `ChoreCreated`, `ChoreAssigned`, `ChoreCompleted`, `PointsAwarded`, `ChoreArchived` (later: `MemberRemoved`, `KeyRotated`, `ChoreScheduled`).
- Event metadata: id, householdId, author, **Lamport clock**, occurredAt (display only).
- State = `Household.replay(events)`: sort by (lamport, author id, event id), apply in order. Invalid events are recorded as rejected and skipped, never fatal.
- Merge = union by event id (grow-only set). Same set => same state on every phone.
- New local event: `lamport = max known + 1`.
- Rules in one place (`Household.check`), used when creating and when importing: author must be a member; no self-award; chores must exist and not be archived; ids/values validated by value objects.

## Identifiers
Random 128-bit, base64url (`[A-Za-z0-9_-]{8,64}`), validated in the domain. They become file names, so validation also prevents path traversal.

## Outbound ports
| Port | Production adapter | Fake |
|---|---|---|
| `EventStore` (households, load, append) | JSON-lines file per household in app-support dir | in-memory map |
| `LocalIdentity` (member id, public key) | secure storage | fixed values |
| `EventSigner` (sign, verify) | Ed25519 over canonical JSON | deterministic fake signature |
| `GroupKeyStore` | secure storage | in-memory |
| `SyncBundleCodec` (encode/decode encrypted bundle) | XChaCha20-Poly1305, household id as AAD | in-memory wire |
| `SyncTransport` (send file, receive file) | share sheet + document picker | in-memory |
| `Clock`, `IdGenerator` | system UTC, `Random.secure()` | fixed / sequential |

## Sync protocol
- Bundle file: `CHR1` magic | u8 id length | household id | AEAD box(JSON `{household, events:[{e, sig}]}`).
- Import: size check (<= 5 MB) -> decrypt with that household's key -> parse strictly -> drop known ids -> sort all events -> replay step by step, verifying each NEW event's signature with the author key known at that point -> append accepted events.
- `HouseholdCreated` is accepted only when the device has no events for that household (prevents a forged root that sorts first).
- Whole log sent every time (households are small); compaction only with a measured need.

## Join flow (R2)
Join request (public) -> existing member signs `MemberJoined` -> invite = group key + full log, encrypted with Argon2id(passphrase) -> passphrase spoken in person -> invitee imports.

## UI
Material 3. Screens: Create/Join household, Chores (assign, done, archive), Points (ranking, give points), History, Sync (send/receive). Controller translates input into use-case calls and maps error codes to messages.
