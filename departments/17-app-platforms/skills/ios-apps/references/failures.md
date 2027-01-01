# iOS failures: sign, cause, repair

## A. SwiftUI

| Sign | Cause | Repair |
|---|---|---|
| View does not change | Model is not `@Observable`, or the value is changed inside of something that is not | Observe it. Structs instead of classes |
| State is suddenly empty | `id` or the place has changed (`if` around it) | Stable id, state higher |
| Model is made again and again | `@ObservedObject` or plain `let` for something that the view owns | `@State` with `@Observable`, `@StateObject` in old code |
| Old value in a text field of the next element | State was copied at `init` | `.id(item.id)`, or a binding |
| `Modifying state during view update` | Changed in `body` | In an action, `.task`, `.onChange` |
| List jumps, animates wrongly | Position as id, double ids | Real ids |
| Slow scrolling | Much work in `body`: formatting, sorting, pictures in full size | Calculate before, smaller pictures. Instruments: SwiftUI |
| `The compiler is unable to type-check this expression in reasonable time` | Too large an expression | Cut into small views and values with types |

`let _ = Self._printChanges()` in `body` shows why it is drawn. Only for searching.

## B. Concurrency

| Message | Repair |
|---|---|
| `Main actor-isolated property can not be referenced from a nonisolated context` | Where should it run? Mostly everything on the main actor is right |
| `Sending 'x' risks causing data races` | `struct`, or make it **there**, where it is needed |
| `Capture of non-sendable type` | The same |
| `Publishing changes from background threads is not allowed` | `await MainActor.run`, or better: the model is `@MainActor` |

`@unchecked Sendable` and `nonisolated(unsafe)` are promises that **you** must keep. With a reason in the line.

Hangs: `Task { }` in a button does not end when the view goes. `withCheckedContinuation` that is never called, or twice (crash). An actor lets others in at each `await`: check the state again afterwards.

## C. Crashes

Read the report: type, thread, first own line. Symbols must be there (dSYM).

| | |
|---|---|
| `Unexpectedly found nil while unwrapping` | `!`. `guard let` |
| `Index out of range` | List changed in between |
| `EXC_BAD_ACCESS` | Memory: unsafe pointers, C library, race. Address Sanitizer, Thread Sanitizer |
| `0x8badf00d` | The system killed it: main thread blocked for too long, mostly at the start |
| `0xdead10cc` | Holds a file or database lock in the background (shared folder) |
| Killed without a report, `jetsam` | Memory. Pictures! A photo with 12 megapixels needs 48 MB |

## D. Memory

Memory graph in Xcode. The usual circle: a closure holds `self`, and `self` holds the closure. `[weak self]` for things that live long (timers, observers). Not needed in a short `Task`. Look: does `deinit` come, when you leave the screen?

## E. Start and hangs

Instruments: App Launch, Time Profiler, Hangs. At the start only what the first screen needs. SDKs later. Nothing synchronous with network, files, database on the main thread. Main thread blocked for more than 250 ms is felt.

## F. Build

- Since the new Xcode: packages without a version that fits. `Package.resolved` into git.
- Previews do not start: a part of the app runs at the start. Own package for views.
- `Command PhaseScriptExecution failed`: the reason stands above it.
- Delete DerivedData: helps, and hides the reason. Once is fine.

## G. Works here, and not there

Region (`1,5` or `1.5`: use `.formatted()` and parse with a fixed language for the server), 12-hour clock, other calendar, largest text, no network at the first start, parents' control, company phones, VPN, full storage.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
