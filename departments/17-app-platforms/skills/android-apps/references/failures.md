# Android failures: sign, cause, proof, repair

## A. Compose

| Sign | Cause | Repair |
|---|---|---|
| Does not change | A normal list or field was changed, no `State` | `mutableStateOf`, `StateFlow`, new list instead of changing it |
| Is drawn much too often | Unstable parameter, lambda, state read too early | Layout Inspector shows the numbers. `derivedStateOf`, read in a lambda, compiler report |
| Endless drawing | State is written in the function that reads it | Into an event or effect |
| List jumps, wrong line keeps its state | No `key` | `items(list, key = { it.id })` |
| Effect runs again or never | Wrong key | Key = what it depends on |
| Old value in an effect | | `rememberUpdatedState` |
| Keyboard covers the field | | `imePadding`, edge to edge is the rule since target 35 |
| Scrolling is sticky in debug | Debug is always slow | Measure the release build |

## B. Lifecycle

- State gone after hours in the background: process was ended. `SavedStateHandle`. See the table in the skill.
- Twice loaded after rotation: loading belongs into the ViewModel.
- `collect` goes on in the background: `repeatOnLifecycle`, or `collectAsStateWithLifecycle`.
- Event (message, navigation) twice or lost: as part of the state, and mark it as done.
- `TransactionTooLargeException`: too much in `savedState` or an `Intent`. Only ids (limit about 1 MB for everything).

## C. Crashes

`adb logcat --buffer=crash`, Play Console. Unreadable? `mapping.txt` of this version.

| | |
|---|---|
| `NullPointerException` from a library or JSON | Data from outside are not what Kotlin believes. Check at the border |
| `IllegalStateException: Can not perform this action after onSaveInstanceState` | Fragment after the end. Lifecycle |
| `ForegroundServiceStartNotAllowedException` | Started from the background. WorkManager |
| `SecurityException` | Permission was taken away in the meantime |
| `ClassNotFoundException`, `NoSuchMethod` only in release | R8 has removed it. Reflection: keep rule for **this** class. Look for rules of the library |
| `OutOfMemoryError` | Pictures in full size. LeakCanary in debug |
| Only on one maker or model | Its system. Look at numbers by model, rent this phone (device farm) |

## D. ANR ("app does not respond")

Main thread does not answer for 5 seconds. The report shows what it did:

| Stands at | |
|---|---|
| `Binder.transact` | Question to the system or another app. Not on the main thread |
| `SharedPreferences.awaitLoadedLocked`, `QueuedWork.waitToFinish` | `SharedPreferences`. DataStore |
| `SQLite...` | Database on the main thread |
| Lock | Who holds it? |
| `nativePollOnce` | It did nothing: the picture came too late, or the phone was overloaded |
| `BroadcastReceiver` | Work in `onReceive`. `goAsync` or WorkManager |

`StrictMode` in debug finds most of them before.

## E. Background does not run

Battery saver of the maker, app was "forced to stop" by the user, limits for seldom used apps (buckets), condition of the work not fulfilled. `adb shell dumpsys jobscheduler`, and the inspector for background tasks. Nothing is guaranteed to the minute. What must happen exactly, the server does (push).

## F. Build

| | |
|---|---|
| `Duplicate class` | Two libraries bring the same. `./gradlew app:dependencies` |
| `Unsupported class file major version` | JDK does not fit to Gradle. JVM toolchain |
| Kotlin, KSP and Compose do not fit | Raise them together |
| Slow | Configuration cache, build cache, KSP instead of KAPT, fewer modules with everything |
| `INSTALL_FAILED_UPDATE_INCOMPATIBLE` | Other signature. Uninstalling deletes data: ask |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
