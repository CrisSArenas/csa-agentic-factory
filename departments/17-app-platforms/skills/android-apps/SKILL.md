---
name: android-apps
description: "Builds, repairs and releases Android apps with Kotlin and Jetpack Compose: state, recomposition, coroutines, lifecycle, storage, background work, permissions, performance, R8, tests and Google Play. Use for Compose screens that redraw too often, lost state on rotation or process death, crashes and ANRs, WorkManager, target SDK deadlines, 16 KB pages, Play Console rejections, signing, or moving from XML views."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Android apps

On Android, your app runs on thousands of kinds of phones, and the system may end the process at any time to save battery. So test on a cheap, old phone with little memory. What works there works everywhere. What only works on your phone is a prototype.

## When to use

- New app or feature with Kotlin and Compose, or with XML views
- State is lost, screen redraws, jumps
- Crash, ANR, battery, start, size
- Background work, permissions
- Play Store: deadlines, signing, refusal
- One code for two systems: `cross-platform-apps`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Building, tests, emulator, `adb` with a test phone | Upload to Play, changes of signing keys |
| Reading crash reports | New permissions, new SDKs that collect data |

The upload key never goes into git. No secret in the app: anybody can unpack it.

## Steps

### 1. Ground

`./gradlew build`, versions in `libs.versions.toml`, `minSdk`, `targetSdk`, `compileSdk`. Which deadlines are running? See [release](references/release.md).

### 2. Structure

```
UI (Compose)  ->  ViewModel (state)  ->  Repository (truth)  ->  database, network
```

State flows down, events go up. One `UiState` for a screen, as an immutable `data class` or `sealed interface`: loading, content, error, empty.

```kotlin
class OrdersViewModel(private val orders: OrderRepository) : ViewModel() {
    val state: StateFlow<OrdersUiState> = orders.all()
        .map<List<Order>, OrdersUiState> { if (it.isEmpty()) OrdersUiState.Empty else OrdersUiState.Content(it) }
        .catch { emit(OrdersUiState.Failed) }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), OrdersUiState.Loading)
}
```

In the screen: `collectAsStateWithLifecycle()`.

### 3. What must survive what?

| | Rotation | Process is ended |
|---|---|---|
| `remember` | No | No |
| `ViewModel` | Yes | **No** |
| `rememberSaveable`, `SavedStateHandle` | Yes | Yes, small things |
| Room, DataStore | Yes | Yes |

Try it: developer options, "Don't keep activities", and `adb shell am kill PACKAGE` in the background.

### 4. Compose

Small functions without state ("state hoisting"). `LazyColumn` with `key`. Read state as late as possible (`Modifier.offset { }`). Work in `LaunchedEffect` with the right key, never in the function itself. Lists as immutable ones.

### 5. Coroutines

`viewModelScope`, never `GlobalScope`. `withContext(Dispatchers.IO)` belongs into the repository, and not into the screen. `CancellationException` is passed on. End times for everything.

### 6. Background

Must happen, also after a restart: **WorkManager**. Now and visible (navigation, music): foreground service with the right type. Exact to the minute: alarm, only for clocks and calendars. Everything else is stopped by the system, and differently by each maker.

### 7. Permissions

As few as possible. For photos the **photo picker**: no permission at all. Ask when it is clear why. It goes on without.

### 8. Quick and small

R8 on (`isMinifyEnabled`, full mode), resources shrunk, Baseline Profile, App Startup cleaned. Measure with Macrobenchmark on a real, slow phone, in the release build.

### 9. For all

TalkBack, font size 200%, 48 dp, dark, tablets and folding phones: from a certain size on, newer systems ignore a fixed orientation.

### 10. Test and release

Logic with JUnit and Turbine. Compose tests for important screens. Room with real migrations. Then internal track -> closed -> production in steps of 1, 5, 20, 50, 100%. New things behind a switch.

## Done when

- Process killed in the background, and the user is where they were
- User-perceived crashes below 1.09%, ANR below 0.47% (limits of Play), better far below
- Release build with R8 was tested, and not only debug
- Old phone with 3 GB: start below 2 seconds

## Common mistakes

- Only testing rotation, and believing that state is safe.
- Network in a composable.
- `LaunchedEffect(Unit)` with something that changes.
- A foreground service for everything.
- R8 switched off, because "it crashed". Keep rules are missing.
- `lateinit` for things that come from the network.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Compose, lifecycle, crash, ANR, build |
| [references/release.md](references/release.md) | Deadlines, signing, steps, refusals |
| [references/decisions.md](references/decisions.md) | Compose or views, libraries, modules, versions |
| [references/example.md](references/example.md) | 2.3% ANR, and a hidden app |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
