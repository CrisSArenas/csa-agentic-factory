# Running tests, by language

The quickest round wins. So first: how do I run **one** test, and how by itself with each saving?

| | One | By itself | Slowest | In random order |
|---|---|---|---|---|
| Python, pytest | `pytest path::test -x` | `pytest-watcher` | `--durations=10` | `pytest-randomly` |
| Node | `node --test --test-name-pattern="coupon"` | `--watch` | In the report, with duration | Not built in. Use separate runs |
| Vitest | `vitest run -t "coupon"` | `vitest` | Reporter `verbose` | `--sequence.shuffle` |
| Java, Maven | `mvn test -Dtest=CouponTest#refusesExpired` | IDE | Reports of Surefire | `junit.jupiter.testmethod.order.default` |
| .NET | `dotnet test --filter "Name~Coupon"` | `dotnet watch test` | `--logger "trx"`, duration in the file | A test orderer in xUnit |
| Go | `go test -run TestCoupon ./cart` | | `-json` | `-shuffle=on` |
| Rust | `cargo test coupon` | `cargo watch -x test` | `cargo nextest` | Nightly: `-- -Z unstable-options --shuffle` |
| Swift | `swift test --filter Coupon` | | | `.serialized` only where needed, others run mixed |
| Playwright | `npx playwright test -g "coupon"` | `--ui` | HTML report | `fullyParallel` |

## The clock

| | |
|---|---|
| Python | Parameter `today`, or `time-machine` |
| JavaScript | Parameter, `vi.useFakeTimers()`, `mock.timers` in Node |
| Java | `Clock` as a parameter |
| .NET | `TimeProvider` |
| Go | `testing/synctest`, or a function `now` |

A parameter is always the simplest.

## The real database

Testcontainers in all larger languages: a fresh PostgreSQL for the run. Each test in a transaction that is taken back. SQLite instead of PostgreSQL: another program, other results.

## Random values

`hypothesis` (Python), `fast-check` (JavaScript), `jqwik` (Java), `FsCheck` (.NET), `testing/quick` and fuzzing (Go), `proptest` (Rust). Good rules to check:

- There and back: `parse(format(x)) == x`
- In another order, the same result
- Twice is like once
- Never: negative, above the maximum, lost letters
- Equal to a simple, slow version

They print the **smallest** example that fails. Take it over as a normal test.

## In the pipeline

All, side by side, in random order, with the seed in the output, so that you can repeat it. Nothing skipped without a task. Above five minutes: look at the ten slowest.
