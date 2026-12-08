# 0018: Wi-Fi test builds for native Android apps

**Status:** Accepted (2026-12-08). Extends 0015 to `stack/kotlin-android`.

## Context
ADR 0015 wrote down Gus's Wi-Fi install workflow for Flutter kits. LearnApp (now Rekollu), the first `kotlin-android` project, uses the same workflow but its kit said only "run installDebug". A review of that repo found two ways an update could fail and force an uninstall, which wipes progress because backups are off: local builds always had `versionCode` 1, so they were refused as downgrades once a CI build was installed; and installs only work while the computer's debug key matches the one CI signs with, with no backup of that key.

## Decision
The Kotlin Android stack standards gain the same section as Flutter, adapted: debug builds (`assembleDebug`) installed with `adb install -r`, `make phone-pair` and `make phone` verbs, PowerShell commands, the separate pairing and connect ports, how to see the installed build and how to install a CI APK. Two rules are added: `versionCode` only grows for every build, local or CI (derived from the build time unless set); and one debug keystore is shared by local builds and CI (as a CI secret), with a private backup because a CI secret cannot be read back. Settings deny reading `adbkey`. Backups stay off (MASVS); the standards say that an uninstall therefore loses data.

## Alternatives
- **versionCode from the git commit count:** CI checks out one commit, so the count is 1 there; time-based codes work in both places.
- **Turn on Android backup to survive uninstalls:** copies learning data to Google's cloud, against the zero-data-leaving-the-phone rules of these projects; a project may decide otherwise in its own ADR.
- **Release key for test builds:** a secret to manage before it is needed (same as 0015).

## Consequences
Builds are no longer byte-for-byte reproducible in `versionCode`; acceptable for test builds. Existing `kotlin-android` projects add the two verbs, the version-code rule and the `.gitignore` lines after `copier update`.
