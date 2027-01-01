# Cross-platform decisions

## The frameworks

State of 2027-01-01. Look at the pages.

| | How it draws | Strong | Look at |
|---|---|---|---|
| React Native + Expo | Real parts of the system | React knowledge, updates over the air, feels native | Native modules. Each second month a version (0.89 in December 2026), Expo follows with an SDK. The old architecture is gone |
| Flutter | Draws everything by itself | Equal everywhere, animations, good tools | Own language (Dart). New looks of iOS come later. Larger app |
| Kotlin Multiplatform | Logic shared, screens native or with Compose Multiplatform | Comes in piece by piece, no risk for the surface | iOS people must live with Kotlin |
| .NET MAUI | Parts of the system | C#, company apps | Fewer people, fewer ready parts |
| Web app (PWA), Capacitor | Browser | One code with the website | Push and background on iOS are limited |

## Native, or together?

Calculate for three years:

```
two native:     2 x work for screens and logic + 2 x care
together:       1 x + the 20% in both languages + upgrades + somebody who knows both systems
```

Mostly the second one saves 30 to 40%, and not 50. (Our experience, not a study.) If the 20% are really 50%, it saves nothing.

Two people who know both systems: native is possible. One web person: React Native, **plus** somebody for native things by the hour.

## With or without Expo?

With. React Native itself recommends using a framework. Own native code is possible (config plugins, Expo Modules). "Eject" belongs to the past.

## Updates over the air

| May | May not |
|---|---|
| Repair JavaScript, text, pictures | Change native code |
| Small changes of something that exists | Change the purpose of the app, get around payment rules |

Rules: signed. Only to the fitting native version (`runtimeVersion`). 5% -> 25% -> 100%. It goes back by itself, if the app dies at the start. And don't forget: new users get the version from the **store**. So also send a store version regularly.

Flutter: not built in. Services exist.

## Sharing logic only

Good candidates: rules (prices, permissions), sync, network, formats. Bad: screens, animations. Begin with **one** piece, with a clear edge and many tests. With Kotlin Multiplatform or a Rust core (`uniffi`).

## Getting out again

Keep logic free of the framework: normal functions, in own files. Then a screen can become native (possible in all of them, one by one). Who has everything in components must write everything anew.

## Checked

Checked on 2027-01-01: [React Native](https://reactnative.dev/docs/getting-started), [its architecture](https://reactnative.dev/architecture/landing-page), [Expo](https://docs.expo.dev/), [speed in Flutter](https://docs.flutter.dev/perf/best-practices), [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform.html).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
