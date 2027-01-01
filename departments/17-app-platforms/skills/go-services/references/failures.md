# Go failures: sign, cause, proof, repair

## A. Goroutines do not end

Number: `runtime.NumGoroutine()`, metric `go_goroutines`. Rises with time: leak. Who?

```
curl -s localhost:6060/debug/pprof/goroutine?debug=1 | head -40
```

Sorted by place, with the number. The usual ones:

| Stands at | Cause | Repair |
|---|---|---|
| `chan send` | Nobody listens anymore: the receiver left after an end time | Channel with room for 1, or `select` with `ctx.Done()` |
| `chan receive` | Nobody closes it | The **sender** closes |
| `IO wait` in `persistConn.readLoop` | Body not closed | `defer resp.Body.Close()`, read it to the end |
| `select` in an own loop | No case for the end | `case <-ctx.Done(): return` |
| `sleep` | Endless loop without context | |

## B. Races

`-race` in tests, and once in the test environment with load (two to ten times slower). The message shows both places. Sign without it: `fatal error: concurrent map writes`, values that are impossible.

A race is never harmless. "It is only a counter" is the beginning.

## C. Deadlock

`fatal error: all goroutines are asleep`: good, Go has found it. With a web server it does not, because one is always awake. Then the goroutine list: many at `sync.Mutex.Lock`. Who holds it? Two locks in different order, lock held while something is sent into a channel, or `Lock` twice in the same one.

## D. Surprises

| Sign | Reason |
|---|---|
| `if err != nil` is true, and `err` prints `<nil>` | A typed `nil` pointer in an interface. Return `nil` itself |
| `range` over a map has another order each time | On purpose. Sort the keys |
| A change in a loop is lost | `for _, v := range` gives a copy. `s[i].x = ...` |
| Somebody else's data change | Two slices, one array. `slices.Clone` |
| JSON leaves out a field | Small letter at the beginning |
| `0` and "missing" are the same in JSON | Pointer, or `omitzero` |
| Text cut in the middle of a letter | Index counts bytes. `[]rune`, or `utf8` |
| `time` compared with `==` | `Equal` |
| `defer` did not run | `os.Exit`, `log.Fatal` |
| `context canceled` in the log | The visitor left. Not an error of yours |
| `context deadline exceeded` | Whose end time? Name it: `context.WithTimeoutCause` |

## E. Memory and speed

```
go test -bench . -benchmem -count 10 | tee new.txt ; benchstat old.txt new.txt
go tool pprof -http=: http://localhost:6060/debug/pprof/heap      (also: profile?seconds=30, allocs, mutex, block)
```

- Memory rises: heap profile, twice, `-diff_base`. Often not a leak, but a small slice that holds a giant array.
- Processor in `mallocgc`: many small objects. Slices with known size, `strings.Builder`, no conversion between `[]byte` and `string` in the loop.
- Processor in `encoding/json`: only the needed fields, or the newer `json/v2`, if your version has it finished.
- p99 bad and p50 good: lock, database pool, GC with little memory.
- Killed at the limit: `GOMEMLIMIT` is missing.

## F. HTTP

| Sign | Cause |
|---|---|
| `EOF`, `connection reset` now and then | The other side closed a resting connection. `IdleConnTimeout` shorter than theirs |
| Thousands of `TIME_WAIT` | Body not read to the end, or a new client each time, or `MaxIdleConnsPerHost` (2!) |
| Slow visitors block everything | No end times in the server |
| 200 although an error came | The header was already written. First calculate, then write |
| `superfluous response.WriteHeader call` | `return` is missing after `http.Error` |

## G. Module

`go mod tidy`, `go mod why -m X`. Private: `GOPRIVATE`. `replace` with a path on your computer does not belong into git. Checksum does not fit: do **not** switch it off. Somebody has changed a version afterwards.

## H. Tests that are only sometimes green

`go test -race -count=100 -run NAME`. Mostly: order of a map, real time, a fixed port, a shared folder (`t.TempDir()`), or a goroutine that writes after the end of the test. Repair it, don't repeat it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
