# 0002: Sync by file exchange through the OS share sheet

**Status:** Proposed (confirm in Phase 0)

## Context
Members must share chores, assignments, points and history without a server. Security is paramount: the app must not request internet, camera, location or any permission that is not strictly needed.

## Decision
A sync is one encrypted file (`household-<id>.chores`) containing the household's full event log.

- **Send:** written to the app's temp dir, handed to the OS share sheet (`share_plus`).
- **Receive:** picked with the OS file picker (`file_selector`: `ACTION_OPEN_DOCUMENT` / `UIDocumentPicker`).
- The **OS** performs the proximity transfer (Quick Share / Nearby Share, AirDrop, Bluetooth) or any channel the user picks. The app holds **no** Bluetooth, network, storage or location permission.
- The transport is a port (`SyncTransport`), so a direct Bluetooth adapter can be added later without touching domain or use cases.

### Joining a household (Phase 4, designed here)
1. New member taps "Join": the app shows a **join request** file (member id, display name, public key; no secrets) to share with an existing member.
2. Existing member imports it, confirms the name, and the app records `MemberJoined` signed by them.
3. The app creates an **invite** file: group key + full log, encrypted with a key derived (Argon2id) from a random 6-word passphrase shown on screen. The passphrase is **read aloud in person**, never sent with the file. Physical presence is the trust anchor.
4. New member imports the invite and types the passphrase; from then on, normal sync files work.

## Alternatives
| Option | Permissions | Why not (now) |
|---|---|---|
| Direct Bluetooth LE (custom GATT) | Android 12+: `BLUETOOTH_SCAN` (neverForLocation), `BLUETOOTH_CONNECT`, `BLUETOOTH_ADVERTISE`; iOS: `NSBluetoothAlwaysUsageDescription` | Adds permissions and a complex, hard-to-test protocol. Possible later adapter. |
| Google Nearby Connections | Bluetooth + Wi-Fi + location-class permissions, Play Services (Android only) | Not on iOS; many permissions. |
| QR codes | Camera | Camera permission; QR too small for a full log. |
| Local Wi-Fi (mDNS/sockets) | `INTERNET`, iOS Local Network | Requires the internet permission we must not have. |
| Server / cloud | `INTERNET` | Out of scope by requirement. |

## Consequences
- Zero permissions, enforced in CI (`config/android-permissions.allowlist`, `tool/check_*`).
- Sync is manual (two taps per direction). Acceptable for a household; revisit with a concrete need.
- The full log is sent each time. Households produce few events (years of daily chores = low MB). `maxBundleBytes` = 5 MB; compaction is a later decision.
