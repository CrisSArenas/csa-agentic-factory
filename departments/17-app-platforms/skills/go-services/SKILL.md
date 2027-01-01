---
name: go-services
description: "Builds and repairs Go services and tools: project layout, errors, context, goroutines and their end, channels, interfaces, HTTP servers and clients, database use, tests, profiling and releases. Use for goroutine leaks, data races, deadlocks, 'context deadline exceeded', nil interface surprises, memory growth, slow Go code, a new service or command line tool in Go, or reviewing Go code."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Go services

Go is small on purpose. Good Go looks boring: clear names, errors that are handled where they come, no cleverness. The difficult part is not the language, but everything that runs at the same time: who starts a goroutine, **who ends it**, and who may touch this variable.

## When to use

- New service, tool or library in Go
- Leaks, races, deadlocks, end times
- Memory, speed
- Reviewing Go code written by others
- For containers use `container-images`. For the form of an API use `api-design`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Building, tests, `-race`, `govulncheck`, profiles in test | New dependencies, changing the `go` version |
| | `pprof` in production: only on an inner port |

`net/http/pprof` in the normal router opens it to the world. Own port, inside only.

## Steps

### 1. Ground

`go version`, `go.mod`, then `go build ./... && go vet ./... && go test -race ./...`. Green?

### 2. Layout

```
cmd/shop/main.go        small: settings, putting together, start, stop
internal/order/         one package for one subject
internal/payment/
```

Packages are named after what they **give**, and not `utils`, `common`, `models`. No `pkg/` without a reason.

### 3. Errors

```go
if err != nil {
	return fmt.Errorf("load order %s: %w", id, err)
}
```

Say what was tried, with `%w`. Either write it to the log **or** return it, never both. Compare with `errors.Is` and `errors.As`. `panic` only for mistakes in the program itself.

### 4. Context

First parameter, from the request to the database. Never stored in a struct. Each call to the outside has an end. `cancel` is always called.

### 5. Goroutines

Before you write `go`: how does it end? Who waits for it? Who gets its error?

```go
g, ctx := errgroup.WithContext(ctx)
g.SetLimit(8)
for _, id := range ids {
	g.Go(func() error { return load(ctx, id) })
}
if err := g.Wait(); err != nil {
	return fmt.Errorf("load orders: %w", err)
}
```

Shared data: one owner, or a mutex beside the field that it protects. Channels for handing over, mutex for state.

### 6. Interfaces

Small, and defined **where they are used**. Accept interfaces, return structs. Not one for each struct "for tests".

### 7. HTTP

Server with end times (`ReadHeaderTimeout`, `ReadTimeout`, `IdleTimeout`), limit for the body (`http.MaxBytesReader`), clean end with `Shutdown`. Client: **one**, used again, with `Timeout`. Not `http.Get`. Body is read and closed.

### 8. Database

`SetMaxOpenConns` (otherwise without a limit), `SetConnMaxLifetime`, always `...Context`, `rows.Close()` and `rows.Err()`. `sqlc` or `pgx` instead of a large ORM.

### 9. Test

Tables of cases, `t.Parallel()`, `t.Context()`, `httptest`. With time and goroutines: `testing/synctest`. Always `-race` in the pipeline. Fuzzing for everything that takes text apart.

### 10. Prove it

`go vet`, `staticcheck` or `golangci-lint`, `govulncheck ./...`, and a start with `SIGTERM` after ten seconds.

## Done when

- `go test -race ./...` is green, several times (`-count=10`)
- Number of goroutines comes back after load
- Each `go` has an answer to: how does it end?
- Each exported thing has a sentence, or is not exported

## Common mistakes

- `defer` in a loop: closed only at the end of the function.
- `err` covered by `:=` in an inner block.
- A `nil` pointer in an interface is **not** `nil`.
- `append` to a part of a slice changes the original.
- Writing into a `nil` map.
- `time.After` in a fast loop, before Go 1.23.

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | Leak, race, deadlock, memory, surprises |
| [references/decisions.md](references/decisions.md) | Versions, libraries, generics, structure |
| [references/example.md](references/example.md) | 41,000 goroutines |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
