# Rust decisions

## Rust, or something else?

| Good | Less good |
|---|---|
| Must be quick **and** steady (no pauses) | A normal web program with forms |
| Little memory: edge, devices, many copies | Trying out an idea quickly |
| Reading foreign formats, safety counts | The team has nobody who knows it, and the date is near |
| A quick part for Python (`pyo3`), Node (`napi`), browser (WASM) | |

Calculate three to six months until a team is as quick as before. A small quick part in the existing program is often the better start than a new service.

## Versions

State of 2027-01-01: 1.100 is the newest, edition 2024. A new version comes every six weeks, and only the **newest** gets repairs. In the project: `rust-toolchain.toml` with a fixed version, raised each quarter. `rust-version` in `Cargo.toml` says what your library needs at least.

## Which crate?

| Need | First |
|---|---|
| Async | `tokio` |
| Web | `axum` |
| HTTP client | `reqwest` with `rustls` |
| Data forms | `serde`, `serde_json` |
| SQL | `sqlx`. ORM: `diesel`, `sea-orm` |
| Errors | `thiserror`, `anyhow` |
| Logs and traces | `tracing` |
| Command line | `clap` |
| Dates | `jiff` or `time` |
| In parallel | `rayon` |

Before a new one: last release, number of people behind it, `cargo tree` (what does it bring?), `unsafe`, license. `cargo add --no-default-features`, and only what is needed.

## Async or threads?

Below some hundred connections, or for tools: threads, `std::thread::scope`, `rayon`. Simpler, and the messages are kinder. Thousands of waiting connections: async. Calculating: never in async.

## Shared state

| | |
|---|---|
| Read only | `Arc<T>` |
| Seldom changed | `arc_swap`, or `Arc<RwLock<T>>` |
| Changed shortly | `std::sync::Mutex`, released before `await` |
| Must be held over `await` | `tokio::sync::Mutex`. Better: a task that owns it, and `mpsc` |
| A counter | `AtomicU64` |

## Generic, or `dyn`?

`impl Trait` in parameters for small things. `Box<dyn Trait>` or `Arc<dyn Trait>` if there are several kinds while running, or if building takes too long. The difference in speed is mostly not measurable.

## Build time

1. `cargo check` while writing, and not `build`
2. Quick linker (`lld` is the default on Linux x86 by now, or `mold`)
3. Fewer features, fewer procedural macros
4. Workspace, so that only the changed part is built
5. Cache in the pipeline (`Swatinem/rust-cache`, `sccache`)

## Size and speed of the program

```toml
[profile.release]
lto = "thin"
codegen-units = 1
strip = "symbols"
```

`panic = "abort"`: smaller, but then **one** panic ends the complete service. Mostly fine with several copies, and honest.

## Checked

Checked on 2027-01-01: [editions](https://doc.rust-lang.org/edition-guide/), [how a good interface looks](https://rust-lang.github.io/api-guidelines/), [Tokio and blocking code](https://tokio.rs/tokio/topics/bridging).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
