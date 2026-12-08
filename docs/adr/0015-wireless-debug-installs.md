# 0015: Test builds on a phone over Wi-Fi before release

**Status:** Accepted (2026-12-08).

## Context
On beasy and Parapam, Gus installs test builds on his phone with Android Wireless debugging (`adb pair` once, then `adb connect` and `adb install -r`) instead of a cable. Builds are signed with Android's auto-created debug key (`~/.android/debug.keystore`), so each one installs over the last. It proved fast and easy, but neither project had it written down, and one session nearly introduced a custom signing key that would have forced an uninstall.

## Decision
The Flutter stack standards describe the pre-release workflow, with Windows (PowerShell) commands: debug-key signing (no `android/key.properties` before the store release, back up `debug.keystore`, register its SHA-1/SHA-256 where a service checks the signing certificate), pairing, building and installing in place, and two `make` verbs, `phone-pair` and `phone` (`PHONE=<ip>:<port>`). `debug.keystore` and adb's key (`adbkey`) stay in `~/.android/` and a private backup, never in the repository or CI; the phone address is not committed. Kit settings deny reading `adbkey` (keystores were already denied). Kits stay docs-only: the project writes the two verbs.

## Alternatives
- **A custom key from day one:** the same key later becomes the upload key or is thrown away; either way it is a secret to manage before it is needed.
- **A helper script in the kit:** kits contain no code (spec); the commands are a few lines of `adb`/`flutter`.
- **USB only:** works, but slower day to day.

## Consequences
New Flutter kits get the workflow; existing ones get it with `copier update` and add the two verbs. Switching to the upload key at the store release needs one uninstall per test phone. A lost computer means a new debug key (uninstall, re-register fingerprints) unless `debug.keystore` was backed up.
