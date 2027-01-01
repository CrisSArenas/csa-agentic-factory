---
name: ios-apps
description: "Builds, repairs and releases iOS and iPadOS apps with Swift and SwiftUI: state, navigation, concurrency, storage, offline, memory, background work, privacy, tests, signing and App Store review. Use for SwiftUI views that do not update, Swift 6 concurrency errors, crashes and hangs, launch time, Keychain, push, TestFlight, App Store rejection, privacy manifests, or moving from UIKit."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# iOS apps

An app is a guest on somebody else's phone. It can be thrown out at any moment, has no network in the cellar, and a mistake stays with people until they update. So: state is saved early, everything works badly connected, and each release can be **switched off from outside**, because you cannot take it back.

## When to use

- New app or feature with SwiftUI or UIKit
- View does not update, jumps, hangs
- Errors of Swift concurrency
- Crash, memory, slow start
- Release, signing, review, privacy
- For one code for two systems: `cross-platform-apps`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Building, tests, simulator | Upload to TestFlight or App Store, changes of certificates and profiles |
| Reading crash reports | New permissions, new tracking, new foreign SDKs |

No secret in the app: everybody can read it out. Keys for paid services live on your server.

## Steps

### 1. Ground

Xcode and SDK, lowest iOS, Swift language mode, packages. Build, tests, and once on a **real, old** phone.

### 2. State

One source of truth for each thing.

| | For |
|---|---|
| `let` | Everything that only is shown |
| `@State` | Small, only this view |
| `@Binding` | Child changes something of the parent |
| `@Observable` class, held with `@State` | Model of a screen |
| `@Environment` | For many: user, settings |

What can be calculated is not stored. Views stay small, without network.

### 3. Identity

SwiftUI knows views by their place and `id`. `ForEach` with a real id, and not the position. `.id(x)` throws away the state: on purpose only.

### 4. Concurrency

Swift 6 finds races while building. The simple way for apps: everything lives on the main actor (in new projects this can be the default), and only heavy work goes away on purpose (`@concurrent`, or an `actor`). Types that travel are `Sendable`, mostly `struct`. Work of a view in `.task`: it ends with the view.

### 5. Data

Small settings: `UserDefaults`. Secrets: Keychain. Lists and offline: SwiftData or SQLite (GRDB). Files: the right folder (`Caches` can be emptied at any time). First show what is stored, then ask the network.

### 6. Network

`URLSession` with `async`. Time limit, clear errors, repeat only when it may be. Airplane mode, slow network, answer in an old form: the app lives for years beside new servers. So the server must understand old apps, and an app must be able to say "please update".

### 7. Permissions

Ask at the moment when it is clear why. Give a reason in plain words. And it goes on without. Privacy manifest and reasons for certain interfaces, also of foreign SDKs.

### 8. For all

Dynamic Type up to the largest, VoiceOver labels, contrast, 44 points, less motion, dark, languages with long words and from right to left.

### 9. Test

Logic with Swift Testing. Few UI tests for the most important ways. Screenshots for shared parts. By hand: old phone, full storage, interrupted by a call, killed in the background.

### 10. Release

TestFlight -> staged release over 7 days -> look at crashes each day -> stop if needed. New things behind a switch from your server. Checklist in [release](references/release.md).

## Done when

- Crash-free sessions above 99.8%, start below about a second on an old phone
- Airplane mode and killed in the middle were tried
- VoiceOver and largest text were tried on each changed screen
- The new thing can be switched off without an update

## Common mistakes

- `@ObservedObject var model = Model()`: made new each time.
- Everything in one view of 800 lines.
- `DispatchQueue.main.async` to silence a message.
- Only testing on the newest phone in the office network.
- An `!` for something from the network.
- Showing the question for push messages at the first start.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | View, concurrency, crash, memory, build |
| [references/release.md](references/release.md) | Signing, TestFlight, review, privacy, dates |
| [references/decisions.md](references/decisions.md) | SwiftUI or UIKit, structure, storage, lowest version |
| [references/example.md](references/example.md) | The app that forgot orders |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
