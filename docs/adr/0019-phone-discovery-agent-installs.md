# 0019: Find the phone by mDNS, agent-driven installs, no uninstalls

**Status:** Accepted (2026-12-08). Extends 0015 (Flutter) and 0018 (Kotlin Android).

## Context
Gus's Parapam setup (and Rekollu's `phone.ps1`) installs test builds through a remote session on his computer: he turns on Wireless debugging and says "install". A review of its guide found three things the kits lacked: adb finds a paired phone by itself over mDNS, so the address is rarely needed; the build computer only pulls, builds and installs merged code; and nothing in the Flutter standards stopped a test install from uninstalling. The guide installed with `flutter run --release`, which uninstalls the app (and deletes its data) when the installed copy was signed with another key, and installed packages with plain `flutter pub get`.

## Decision
Both Android stack standards gain: `make phone` without `PHONE` uses the paired phone adb already lists (mDNS auto-connect), else the single `_adb-tls-connect._tcp` entry from `adb mdns services`, else stops and asks for `PHONE`; pairing port versus connect port and the phone's Paired devices list (also for Flutter); an "installs started by an agent" rule: the build computer checks out the default branch or a named branch, pulls fast-forward only, installs dependencies as locked, runs `make phone`, never edits, commits or pushes there, and asks the owner before each install; allow Wireless debugging only on the owner's networks, because newer Android versions turn it back on by themselves on allowed networks. Flutter gains the rule that `make phone` never uninstalls and that test installs do not use `flutter run --release` or `flutter install`.

## Alternatives
- **Keep `PHONE` mandatory:** safe but makes Gus read the port every time; discovery only connects to phones already paired with this computer's adb key, so it widens nothing.
- **Pick the first of several devices:** could install on the wrong phone; stopping is cheap.

## Consequences
Existing projects update their `make phone` recipe (discovery, no uninstall) after `copier update`. No security rule is removed.
