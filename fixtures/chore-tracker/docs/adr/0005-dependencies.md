# 0005: Dependencies

**Status:** Proposed. Every new dependency is added here with reason, alternatives and cost.

| Package | Why | Permissions added | Alternatives considered |
|---|---|---|---|
| `cryptography` | Ed25519, XChaCha20-Poly1305, Argon2id in pure Dart | none | `pointycastle` (lower level, easier to misuse); native libsodium bindings (native code, build complexity) |
| `flutter_secure_storage` | Keys in Keychain/Keystore | none needed (`USE_BIOMETRIC` stripped in release if merged) | Hand-written platform channels (more code to secure) |
| `path_provider` | App-private directory for the event log | none | Hard-coded paths (not portable) |
| `share_plus` | OS share sheet for sending sync files | none (FileProvider) | Platform channel (more code) |
| `file_selector` | OS document picker for receiving sync files | none (SAF / UIDocumentPicker) | `file_picker` (historically merged storage permissions) |

Dev: `flutter_test`, `flutter_lints`.

Policy: versions resolved into the committed `pubspec.lock`; CI installs with `--enforce-lockfile`; Dependabot proposes updates weekly; `osv-scanner` checks the lockfile; `make permissions` rejects any update that adds a permission.
