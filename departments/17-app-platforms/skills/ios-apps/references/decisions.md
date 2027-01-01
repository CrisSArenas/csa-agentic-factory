# iOS decisions

## SwiftUI or UIKit?

New: SwiftUI. UIKit where it is stronger: very special lists and text, camera, old code. Both together is normal: `UIHostingController`, `UIViewRepresentable`. Don't rewrite an app that works. Each **new** screen in SwiftUI.

## Lowest iOS version

The newest minus one or two. Look at **your** numbers, and not at those of the world. Each old one costs: double ways, missing functions, tests. iOS 17 as the lowest gives `@Observable` and a much better SwiftUI.

## Structure

| Size | |
|---|---|
| Up to about 15 screens | One app target, folders by subject. View + model. No library for architecture |
| Larger, several people | Local Swift packages by subject: `OrderFeature`, `Network`, `DesignSystem`. Builds quicker, previews start |
| Team knows TCA or similar | Good. But everybody must learn it |

A model for a **screen**, and not for each small view. Dependencies come from outside (init), so that tests and previews can give others.

## Storage

| | For | Not |
|---|---|---|
| `UserDefaults` | Settings, flags | Secrets, lists |
| Keychain | Token, keys | Large things. It **survives** deleting the app |
| SwiftData | Simple models with SwiftUI, sync with iCloud | Difficult questions, very much data |
| SQLite with GRDB | Offline, much data, sync with an own server, clear migrations | |
| Files | Pictures, documents | |

Migrations: test with a database of **each** version that is still out there.

## Dependencies

Swift Package Manager. CocoaPods goes into retirement: nothing new. Each SDK: size, privacy, start time, what does it send? Ten lines of own code are often better than an SDK with 4 MB. Analytics and advertising are the most frequent cause of wrong privacy answers.

## Background

The system decides **when**, and if at all. So nothing that must happen at 7:00. `BGAppRefreshTask` for refreshing, `BGProcessingTask` for longer things with power, background `URLSession` for up- and downloads, push from the server as a wake-up. What must happen for sure, the server does.

## Push

Ask after the first use, with the use in words. Token changes: send it at each start. Contents with personal things: not in the push, or encrypted with an extension.

## Checked

Checked on 2027-01-01: [dates of Apple](https://developer.apple.com/news/upcoming-requirements/), [rules for review](https://developer.apple.com/app-store/review/guidelines/), [privacy manifest](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files), [moving to Swift 6](https://www.swift.org/migration/documentation/migrationguide/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
