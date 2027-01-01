# Go decisions

## Versions

State of 2027-01-01: 1.27 (August 2026) and 1.26 get fixes. Only the **two newest** ever do. So: upgrade twice a year. It is nearly always without work, because of the promise of Go 1.

The line `go 1.26` in `go.mod` also decides about behavior (the variable of loops is new in each round since 1.22). `toolchain` fixes the exact builder.

## Which library?

First: is it in the standard library? Mostly yes.

| Need | First |
|---|---|
| HTTP router | `net/http`: since 1.22 it knows methods and patterns (`GET /orders/{id}`). More comfort: `chi` |
| Logs | `log/slog` |
| PostgreSQL | `pgx`, with `sqlc` |
| Settings | `os.Getenv` and a struct. Larger: `koanf` |
| Command line | `flag`, or `cobra` for many commands |
| Groups of goroutines | `golang.org/x/sync/errgroup`. Simple ones: `wg.Go` (since 1.25) |
| Compare in tests | `go-cmp`. Or `testify`, if it is there |
| Errors, lists, maps | `errors`, `slices`, `maps` |

Each dependency: who cares for it, how many does it bring, does it need C?

## Layout for larger programs

Start with one package. Cut when a part has its own language. Circular imports are forbidden, and that is a good teacher: if A and B need each other, one of them is cut wrongly.

`internal/` for everything that no one outside should use. So you may change it.

## Generics?

Yes: containers, helpers for slices and maps, types for ids (`ID[Order]`). No: where an interface or two similar functions do. If the signature is longer than the function, leave it.

## Mutex or channel?

| | |
|---|---|
| Protect a map, a counter | Mutex, or `atomic` |
| Hand over work, results, the end | Channel |
| Many read, few write | `RWMutex`, after measuring |
| One value for all, seldom changed | `atomic.Pointer` |

A channel with a size other than 0 or 1 needs a reason with a number.

## Memory in the container

`GOMEMLIMIT` at about 90% of the limit: the collector works harder before it dies. Since 1.25, Go knows the processor limit of the container by itself. `GOGC` only after measuring.

## Delivering

`CGO_ENABLED=0 go build -trimpath -ldflags="-s -w"`, image `distroless/static` or `scratch` with certificates and time zones. `runtime/debug.ReadBuildInfo` knows the commit. Profile-guided: put a profile from production as `default.pgo` beside `main.go`: 2 to 14% by the makers of Go.

## Go, or something else?

Good: network services, tools, infrastructure, many connections. Less: much calculating with matrices (Python, C++), strict types for a difficult subject (Rust, Kotlin, F#), surfaces.

## Checked

Checked on 2027-01-01: [releases](https://go.dev/doc/devel/release), [Go 1.27](https://go.dev/doc/go1.27), [finding races](https://go.dev/doc/articles/race_detector), [memory and GC](https://go.dev/doc/gc-guide), [comments in reviews](https://go.dev/wiki/CodeReviewComments).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
