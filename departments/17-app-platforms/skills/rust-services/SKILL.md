---
name: rust-services
description: "Builds and repairs Rust services, libraries and tools: ownership without fights, errors, async with Tokio, shared state, unsafe, features, build time, tests and releases. Use for borrow checker errors, lifetimes, 'future cannot be sent between threads', blocked async runtimes, unwrap panics, slow builds, large binaries, calling C, or deciding if Rust fits for a service or a part of one."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Rust services

The compiler is not your enemy. It asks a question that other languages ask at night: who owns this, and who may change it at the same time? If you fight with it for an hour, the answer is mostly a simpler design: one clear owner, fewer references, a copy where it costs nothing.

## When to use

- New service, library, tool or a quick part for another language
- Messages about borrowing, lifetimes, `Send`
- Async, panics, slow building
- `unsafe`, C interface
- "Would Rust be right for this?"

## Safety first

| Free to do | Needs a yes |
|---|---|
| `cargo check`, `clippy`, `test`, `audit` | New crates, above all with `build.rs` or procedural macros: they run code while building |
| | New `unsafe` |

`cargo build` in a **foreign** repository already runs foreign code. First look, or use a closed environment.

## Steps

### 1. Ground

`rustc -V`, `rust-toolchain.toml`, edition, `Cargo.lock` in git. `cargo clippy --all-targets -- -D warnings && cargo test`. Green?

### 2. Types that forbid the wrong thing

```rust
pub struct OrderId(Uuid);

pub enum Payment {
    Open,
    Paid { at: OffsetDateTime, receipt: ReceiptId },
    Failed { reason: String },
}
```

Check at the entrance once (`TryFrom`, `FromStr`), and carry the **checked** type from there on.

### 3. Ownership, the simple way

- Functions take `&str`, `&[T]`, `&T`. Structs own: `String`, `Vec<T>`
- A `clone()` of small things is fine. First let it work, then measure
- Lifetimes in structs only for short-lived views
- Somebody shares for long: `Arc<T>`. Changes: `Arc<Mutex<T>>`, or one task that owns it, and a channel

### 4. Errors

Library: own `enum` with `thiserror`. Program: `anyhow` with `.context("read settings")`. `?` instead of `match`. `unwrap` and `expect` only where it cannot happen, with the reason as the text. In a service, a panic ends only this task, and nobody notices it: look at the `JoinHandle`.

### 5. Async

Tokio. Only where many things wait. Rules:

- Nothing that calculates or blocks longer than about 50 microseconds between two `await`. Otherwise `spawn_blocking`, or `rayon`
- No `std::sync::Mutex` held over an `await`
- Each call has an end: `tokio::time::timeout`
- `select!` **stops** the others in the middle. Is that safe there?
- Groups with `JoinSet`, end with `CancellationToken`

### 6. Service

`axum`, `tower` layers for end times, limits, traces. `sqlx` with questions that are checked while building. `tracing` with JSON. `serde` with `deny_unknown_fields` at the entrance, where strict is right. Clean end: `with_graceful_shutdown`.

### 7. Unsafe

Not needed for services. If it is: in one small module, with `// SAFETY:` and the reason, a safe surface around it, and `miri` in the tests.

### 8. Test

Beside the code, plus `tests/` from outside. `proptest` for rules, `cargo-fuzz` for reading foreign formats, `cargo nextest` for speed.

### 9. Prove it

`clippy` without warnings, tests, `cargo deny check` (holes, licenses, doubles), and load with `tokio-console` or a profile.

## Done when

- No `unwrap` in a way that a visitor can reach
- No blocking inside of async. Measured
- Each `unsafe` has a reason, and `miri` is happy
- Build in the pipeline from the cache takes minutes, and not half an hour

## Common mistakes

- Lifetimes everywhere, to save a copy of 30 bytes.
- `Rc<RefCell<...>>` as an answer to each question: the design of another language.
- Async for a tool that reads one file.
- 400 crates for a small service.
- `as` between numbers: cuts silently. `try_from`.
- Measuring without `--release`.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Messages of the compiler, async, panics, build |
| [references/decisions.md](references/decisions.md) | Rust or not, crates, async or threads, size and speed |
| [references/example.md](references/example.md) | A quick service that stood still |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
