# 0100: Kotlin and Jetpack Compose for Android

**Status:** Proposed (confirm in Phase 0)

## Context

<!-- CUSTOMIZE:kotlin-android-context
Two to four sentences: who uses the app on which Android devices, team size, why a native Android-only app fits this project, and where the Gradle project lives (repository root or a named folder). Name pinned versions (JDK, Kotlin, Android Gradle Plugin, compileSdk, targetSdk, minSdk) and, for an existing project, how its package names map to the layers.
-->
(Context not written yet.)
<!-- /CUSTOMIZE -->

## Decision

Native Android in Kotlin with Jetpack Compose, built with Gradle (wrapper and version catalog committed, versions pinned in CI). Domain and application are plain Kotlin with no Android imports; Android, Compose and Room appear only in adapters and bootstrap. Local data in Room in app-private storage; secrets, if any, in the Android Keystore.

## Alternatives

- **Flutter:** one codebase for Android and iOS; adds the Dart toolchain and plugin permission audits when only Android is needed.
- **Kotlin Multiplatform:** shared domain with iOS later; more build setup than one platform needs.
- **React Native / Expo:** adds a JavaScript layer and network-oriented defaults.

## Consequences

First-party tools and libraries (Compose, Room, Android Lint) with no extra runtime. Sealed classes and `when` make domain models exhaustive at compile time. iOS would need a new decision. Gradle, AGP and Kotlin upgrades are explicit PRs; libraries must be audited for merged permissions (`make security`).
