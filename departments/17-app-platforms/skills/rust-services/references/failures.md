# Rust failures: sign, cause, repair

`rustc --explain E0382` explains each number. And read the `help:` lines: they are mostly right.

## A. Borrowing

| Message | Question | Repair |
|---|---|---|
| E0382 `use of moved value` | Who should own it? | Give a reference, or `clone`, or take it back |
| E0502 `cannot borrow as mutable because also borrowed as immutable` | Is the first one still needed? | Use it earlier, copy the value out, split the struct |
| E0499 two mutable at once | | `split_at_mut`, `iter_mut`, or a position instead of a reference |
| E0597 `does not live long enough` | Who lives longer? | Return the owner, and not the reference |
| E0515 `cannot return reference to local variable` | | `String` instead of `&str` |
| E0106 `missing lifetime specifier` | From which input does the output come? | Name it. Or own it |
| E0716 `temporary value dropped while borrowed` | | A `let` for it |

After half an hour at the same place: draw who owns what. If arrows go in a circle: positions in a `Vec`, or ids, instead of references.

## B. Async

| Message | Cause | Repair |
|---|---|---|
| `future cannot be sent between threads safely` | Something is held over an `await` that may not: `MutexGuard`, `Rc` | The message shows the line. End the block before the `await` |
| `async` block may outlive the current function | `tokio::spawn` wants to own everything | `move`, `Arc::clone` |
| `there is no reactor running` | No runtime in this thread | `#[tokio::main]`, `Handle::current()` |
| `Cannot start a runtime from within a runtime` | `block_on` inside of async | `.await`, or `spawn_blocking` |

**Everything stands still, and the processor is quiet or one core is full:** something blocks a worker. `tokio-console` shows "busy" per task. Look for: `std::fs`, `std::thread::sleep`, password hashes, large JSON, a loop without `await`, a C library.

**Something disappears:** the task had a panic, and nobody looks at the `JoinHandle`. Or a `select!` has stopped a half-finished reading. Or the `JoinSet` was dropped: then all its tasks are stopped.

## C. Panics

| | |
|---|---|
| `called Option::unwrap() on a None value` | `ok_or_else`, `let Some(x) = ... else { return ... }` |
| `index out of bounds` | `get(i)` |
| `byte index is not a char boundary` | Text cut by bytes: `chars()`, `char_indices` |
| `attempt to subtract with overflow` | Only in test! In release it turns around silently. `checked_sub`, `saturating_sub` |
| `already borrowed: BorrowMutError` | `RefCell` twice |
| `PoisonError` | Another thread had a panic while holding the lock | 

`RUST_BACKTRACE=1`. In production a hook that writes panics as a log line with the place.

## D. Build

- `linking with cc failed`: a C library is missing. Name after `-l`. Crates with `vendored` or `rustls` instead of OpenSSL.
- `multiple versions of crate`: types with the same name do not fit. `cargo tree -d`.
- Traits: `the trait bound X: Y is not satisfied`. A feature is missing (`serde = { features = ["derive"] }`), or the wrong version.
- Each build new: `build.rs` without `rerun-if-changed`, other flags in editor and terminal (own `target` folder for the editor).
- Cross-building: `cross`, or `cargo-zigbuild`.

## E. Slow

`--release` forgotten? Then: `cargo flamegraph`, `samply`. Usual: `clone` in the loop, `format!` for keys, `HashMap` with the safe and slower hash (`ahash` or `foldhash`, if keys do not come from strangers), reading without `BufReader`, `println!` in a loop.

## F. Memory rises

No leak in the classic sense, but: a `HashMap` that nobody empties, channels without a limit, a `Vec` that never shrinks, tasks that never end. Also: the allocator gives nothing back (`musl` is slow there: `mimalloc` or `jemalloc`).

## G. Unsafe and C

Crash without a message, strange values: `cargo +nightly miri test`. At the border to C: who frees it, can it be null, how long, which thread, may a panic get out (no)? `bindgen` makes the declarations, and you make the safe surface.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
