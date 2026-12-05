# Requirements

IDs are referenced from `docs/plan.md` and tests. Each item lists acceptance criteria (AC).

## Household and members
**R1 Create household.** As a first user I create a household with a name and my display name.
- AC: names validated (household 1-60, display name 1-40 printable chars); a signing key pair and group key are created on device; works offline.

**R2 Join household (in person).** As a new member I join an existing household.
- AC: new member shares a *join request* file (member id, name, public key; no secrets). An existing member imports it and confirms the name. The app produces an *invite* file encrypted with a key derived from a random spoken passphrase (Argon2id); the passphrase is never in any file. After importing the invite with the passphrase, the new member can sync.
- AC: a wrong passphrase reveals nothing and is rate-limited in the UI.

**R3 Leave / remove member.** (Phase 5) Removal rotates the group key; removed member cannot read new sync files.

## Chores
**R4 Create chore.** Title (1-80 chars) and points (1-100).
**R5 Assign / unassign** a chore to a member.
**R6 Complete chore.** Author earns the chore's points; recorded in history.
**R7 Archive chore.** Archived chores cannot be assigned or completed; history kept.
**R8 Recurring chores.** (Phase 5) Daily/weekly cadence with "due" status derived from last completion.

## Points and history
**R9 Award points** to another member (1-100). Self-award rejected.
**R10 Ranking** of members by total points.
**R11 History** list: who, what, points, when (newest first).

## Sync
**R12 Send sync file.** Exports the household's full log as one encrypted file through the share sheet.
**R13 Receive sync file.** Imports via the OS file picker (and later "Open with").
- AC: files > 5 MB rejected before reading; malformed, wrongly encrypted or foreign-household files rejected with a clear message; invalid or forged events rejected individually; importing twice adds nothing.
**R14 Convergence.** Any two phones holding the same set of events show identical state, regardless of exchange order.

## Non-functional
**N1 Permissions:** release Android APK requests none (except AndroidX's app-scoped `DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`); iOS `Info.plist` has no `NS*UsageDescription` and no ATS exceptions. Enforced in CI.
**N2 Offline:** all features work with radios off.
**N3 Privacy:** no logging of names/titles; error messages are codes; backups disabled.
**N4 Accessibility:** large text and screen readers usable on main screens.
**N5 Performance:** opening a household with 10,000 events < 1 s on a mid-range phone.
