# Android decisions

## Compose or XML views?

New: Compose. Old app: new screens in Compose (`ComposeView`), old ones stay until they are touched anyway. Mixed for years is normal. A complete rewrite brings the user nothing.

## Which library?

| Need | First |
|---|---|
| Giving dependencies | Hilt. Small, or for several platforms: Koin, or by hand |
| Network | Retrofit or Ktor, with `kotlinx.serialization` |
| Database | Room |
| Settings | DataStore. Not `SharedPreferences` for new things |
| Pictures | Coil |
| Navigation | The official one with types. For new Compose apps look at Navigation 3 |
| Time and dates | `java.time` |
| Background | WorkManager |
| Secrets | Android Keystore for the key. The old `security-crypto` library is no longer cared for |

Together by the Compose BOM and `libs.versions.toml`. Renovate or Dependabot brings updates each week.

## How many modules?

| | |
|---|---|
| Up to three people | `app` + `core`, or only `app` with good folders |
| More | By subject: `feature:orders`, `core:data`, `core:ui`. Builds only what has changed |

Not by layers (`domain`, `data`, `presentation` for the complete app): then each change touches all three.

## minSdk

Look at your users. 26 to 28 is common today and covers almost everybody. Each level lower costs. `targetSdk` follows the deadline, `compileSdk` is always the newest.

## Use cases, domain layer, mapping?

Only if there are rules that several screens need. A class `GetOrdersUseCase` that only calls `repository.orders()` is a detour.

## Offline

| | |
|---|---|
| Reading offline | Room is the truth for the screen. Network only fills it |
| Writing offline | List of things to send in Room, WorkManager sends, key against double ones, and a clear rule when both sides changed |

## Play or outside?

Companies: managed Google Play, private apps. Outside: own update way, same signature, and the new verification of developers. Plan for both from the beginning, if you need both.

## Kotlin Multiplatform?

Sharing logic with iOS: see `cross-platform-apps`. The Android side stays as it is.

## Checked

Checked on 2027-01-01: [structure of apps](https://developer.android.com/topic/architecture), [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform.html).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
