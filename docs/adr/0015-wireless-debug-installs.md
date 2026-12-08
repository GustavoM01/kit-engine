# 0015: Debug builds on a phone over Wi-Fi

**Status:** Accepted (2026-12-08).

## Context
On beasy and Parapam, Gus installs debug builds on his phone with Android Wireless debugging (`adb pair` once, then `adb connect`) instead of a cable. It proved fast and easy, but each project only had it in his head. The pairing leaves a private key (`~/.android/adbkey`) that grants a shell on every phone that trusts it.

## Decision
The Flutter stack standards describe the workflow and its rules, with two `make` verbs: `phone-pair` and `phone` (`PHONE=<ip>:<port>`). The key stays in `~/.android/` and is never committed, shared or used in CI; the phone address is not committed; Wireless debugging is for debug builds only. Kit settings deny reading `adbkey`. Kits stay docs-only: the project writes the two verbs.

## Alternatives
- **A helper script in the kit:** kits contain no code (spec); the commands are two lines of `adb`/`flutter`.
- **USB only:** works, but slower day to day.

## Consequences
New Flutter kits get the workflow; existing ones get it with `copier update` and add the two verbs to their Makefile. Leaked or retired keys are revoked on the phone (Revoke USB debugging authorisations).
