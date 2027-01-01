# Cross-platform failures: sign, cause, repair

## A. Works on one, and not on the other

| Sign | Look at |
|---|---|
| Android: no network in the release build | Plain `http` is forbidden. Use https |
| iOS: crash when opening camera or photos | Text for the reason is missing in `Info.plist` |
| Android: back button closes the app | Navigation does not know it. Predictive back |
| Text is cut on Android | Line height, font size of the user |
| Shadow, round corners, overlap differ | Each system draws differently. Look at both, test with pictures |
| Date or money wrong only on Android | Language data of the engine. Look if `Intl` can do what you need |
| Keyboard covers the field | Different on both. One common component that solves it once |
| Push only on one | Certificates, channels (Android), permission since Android 13 |

## B. React Native

| Sign | Cause | Repair |
|---|---|---|
| List jerks | Each line is drawn with each change, heavy lines | `FlashList` or `LegendList`, compiler on, small pictures |
| Animation jerks | Runs over JavaScript | Reanimated, native driver |
| `Invariant Violation: ... could not be found` | Native part is missing: new build needed, and not only JavaScript | New development build |
| Crash after an update over the air | New JavaScript, old native part | `runtimeVersion` |
| Since the upgrade: a module dies | Not made for the new architecture | Newer one, or replace |
| Metro does not find something | `npx expo-doctor`, then `--clear` | |
| Two times React | `npm ls react` | |

## C. Flutter

| Sign | Cause | Repair |
|---|---|---|
| First animation jerks | Old engine. Impeller is the default now | Current version |
| Everything is drawn anew | `setState` too high | `const`, smaller widgets, builder only around what changes |
| `RenderFlex overflowed` | Content is larger | `Expanded`, `Flexible`, scrolling. Test with large text |
| `setState() called after dispose()` | Answer came after leaving | `if (!mounted) return;` |
| Jerks when reading JSON | Main isolate | `compute`, `Isolate.run` |
| `MissingPluginException` | Hot restart after a new plugin | Stop, build new |

## D. Building

First ask: native or the framework? Build the native project **alone** (Xcode, Gradle): its message is the real one.

- iOS: Pods or Swift packages do not fit, lowest version too low for a module.
- Android: Gradle, Kotlin, `compileSdk` of a module, 16 KB pages.
- Works locally, not in the cloud: versions not fixed, file not in git, large and small letters in a file name.
- "Delete everything and build new" helps often. Then ask **why**, or it comes each week.

## E. Memory and battery

The same rules as native. In addition: two worlds keep a picture or a listener. Look with the native tools (Instruments, Android Studio), and not only with those of the framework.

## F. Upgrade got stuck

1. Not over three versions at once. One after the other, each one runs and is in git
2. List of all native modules with the state for the target. This is the real work
3. Upgrade Helper (React Native), `npx expo install --fix`, `flutter pub outdated`
4. If one module blocks: replace it **before**
5. Both systems after each step

## G. Nobody feels responsible for native things

The app lives for a year, then a store rule comes, and nobody knows Xcode. So: one person per system, by name, also if it is only for two days a month.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
