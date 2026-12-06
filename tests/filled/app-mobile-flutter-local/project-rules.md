1. **Zero permissions in release builds.** No INTERNET, Bluetooth, camera, location, storage, contacts, notifications. Enforced by the permission audit in CI (`docs/standards/capability-permissions-zero.md`).
2. **No network code.** No HTTP, sockets, analytics, crash reporting, ads, remote config. Enforced by semgrep rules and dependency review.
3. **Sync only by encrypted file exchange.** Any other transport needs a superseding ADR to 0250 and a threat-model update.
