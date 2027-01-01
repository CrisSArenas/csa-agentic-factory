---
name: cross-platform-apps
description: "Chooses, builds and repairs apps with one code for iOS and Android: React Native with Expo, Flutter, Kotlin Multiplatform, .NET MAUI or a web app, including native modules, updates over the air, performance, releases and leaving. Use for deciding between native and cross-platform, build errors on one platform only, janky lists, upgrades, EAS or store releases, or sharing logic between two existing apps."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Cross-platform apps

One code for two systems saves work at the 80% that are equal: screens, rules, network. It costs work at the 20% that are different: camera, background, push, payments, stores. So the question is never "which framework is the best?", but "how large are our 20%, and who will do them?"

## When to use

- "Native or together?" "React Native or Flutter?"
- Building, repairing, speeding up such an app
- It works on one platform, and not on the other
- Upgrades, updates over the air
- Sharing logic between two native apps
- Only one platform: `ios-apps`, `android-apps`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Trials, building, tests on devices | Releases in stores, updates over the air to users |
| | New native modules, upgrade of the framework |

An update over the air reaches everybody within hours, without a check by the stores. It may change only what the stores allow (content, repairs, no new kind of app), and it must be signed.

## Steps

### 1. What is the app?

| | Take |
|---|---|
| Content, forms, no need for the store | A web app (PWA). Ask this first |
| The team knows React | React Native with Expo |
| Own look on all systems, much animation | Flutter |
| Two native apps exist, or Kotlin people | Kotlin Multiplatform for the logic |
| A company with C# | .NET MAUI, after looking at your parts |
| Camera, sound, 3D, watches, car as the core | Native |

More in [decisions](references/decisions.md).

### 2. Try the difficult thing first

List the 20%. Take the most difficult one, build it in **two days** on both systems, on cheap phones. If it does not work, you know it now.

### 3. Structure

```
features/orders/        screen, state, calls
platform/camera/        one interface, two implementations
```

Everything that is different goes through one thin place. `Platform.OS === "ios"` spread over 60 files is a second app in hiding.

### 4. State and data

As in `react-apps`: data of the server in a library, little global state. Offline: SQLite is the truth. Process is ended by the system: test it on both.

### 5. Feel at home

Back gesture, keyboard, selection, date, share, dark, text size: as the **system** does it. People don't compare your two apps with each other. They compare your app with others on their phone.

### 6. Quick

Lists that only draw the visible. Animations on the UI thread. Pictures in the right size. Start without everything. Measure the release build on a cheap Android phone: there it shows first.

### 7. Native parts

Before each module: last release, supports the current architecture, 16 KB pages on Android, privacy manifest on iOS. No care for a year? Look for another one.

### 8. Test

Logic in normal tests. Important ways with Maestro or Detox, integration tests in Flutter, on **both**. By hand: one cheap Android, one old iPhone.

### 9. Release

Two stores, two sets of rules, two deadlines: `ios-apps` and `android-apps`, file release. Staged on both. Updates over the air: own channel for each native version, 5% first, and going back tried.

### 10. Upgrade, twice a year

Small steps. Two years without one: then it is a project of weeks.

## Done when

- The most difficult of the 20% runs on both, on cheap phones
- List scrolls with 55 or more frames on the cheap one
- Airplane mode, killed process, large text were tried on both
- The last upgrade is less than six months old

## Common mistakes

- "95% shared code" as a goal. Nobody uses your code, they use the app.
- Developing only on the iPhone, and looking at Android in the last week.
- Old guides from the net: the architecture of React Native has changed completely.
- A module for each little thing.
- Leaving the system to imitate the other one.
- An update over the air on a Friday for 100%.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | The frameworks, sharing logic, updates, leaving |
| [references/failures.md](references/failures.md) | One platform only, slow, builds, updates |
| [references/example.md](references/example.md) | Two apps, one logic, and what stayed apart |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
