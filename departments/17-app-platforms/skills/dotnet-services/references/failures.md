# .NET failures: sign, cause, proof, repair

## A. It hangs, the processor is quiet

`dotnet-counters monitor -p PID`: `dotnet.thread_pool.queue.length` rises, number of threads rises by one or two each second: **thread pool starvation**. Somebody waits with a thread.

```
dotnet-stack report -p PID
```

Many at `.Result`, `Wait`, `Monitor.Enter`, `GetResult`: there. Repair: async until the end. Raising `SetMinThreads` is a bandage.

Real deadlock: old ASP.NET or a window program, `.Result` on the one thread that should continue. Same repair.

## B. Messages

| Message | Cause | Repair |
|---|---|---|
| `A second operation was started on this context instance` | Two things at once with one `DbContext`. Or an `await` was forgotten | One after the other, or `IDbContextFactory` |
| `Cannot access a disposed object ... DbContext` | Work goes on after the request: `Task.Run` without waiting | Queue and background service with an own scope |
| `Cannot consume scoped service ... from singleton` | Lifetimes | `IServiceScopeFactory` |
| `The LINQ expression could not be translated` | EF cannot make SQL from it | Rewrite, or `AsEnumerable()` **after** the filter |
| `Possible object cycle was detected` | An entity was given out | A record for the answer |
| `SocketException: Only one usage of each socket address` | Ports used up: `new HttpClient()` each time | Factory |
| `The SSL connection could not be established` | Certificate, missing root in the container | Repair it. Not: accept everything |
| `DbUpdateConcurrencyException` | Two changed the same | Good. Load again, ask the user |
| `NullReferenceException` | Nullable is off, or `!` | |
| 400 without a reason | Binding. Look at the body of the answer, `ProblemDetails` | |

## C. EF is slow

1. Show the SQL. Count the commands.
2. N+1: lazy loading in a loop. `Include` or `Select`.
3. Much too many lines: three `Include` of lists multiply each other. `AsSplitQuery`.
4. All columns, with a picture in it. `Select`.
5. Filter in memory: `.ToList().Where(...)`.
6. `Contains` with 5,000 values. A table, or newer versions, which send it as one parameter.
7. A type does not fit (`nvarchar` against `varchar`): the index is not used.
8. `SaveChanges` with 50,000 followed objects. In groups, or `ExecuteUpdate`.

Then `sql-tuning`.

## D. Memory

- `dotnet-counters`: `gc.last_collection.heap.size` by generation. Gen 2 rises and stays: leak. `LOH`: large lists and texts (from 85,000 bytes).
- `dotnet-gcdump collect -p PID`: what kind of objects, how many, who holds them? Two pictures, compare. Smaller and quicker than a complete dump, and without contents.
- The usual ones: events with `+=` and never `-=`, `static` lists, `MemoryCache` without `SizeLimit`, `HttpClient` handlers, timers, `IDisposable` not closed.
- Memory high and steady, many cores: that is Server GC, no leak.

## E. Background

- A `BackgroundService` throws: since .NET 6, the **whole** program ends. That is good. Catch what is expected, for each round.
- It blocks the start: no `await` before the first long work.
- Two copies, each runs the job. Lock in the database, or a system for jobs.
- At stopping, work is lost: `HostOptions.ShutdownTimeout`, respect the token.

## F. After an upgrade

Another time zone data or language in Alpine images (`InvariantGlobalization`). JSON is stricter. Cookies `SameSite`. New analyzers give 300 warnings: take them in groups. Port in the image is 8080 since .NET 8, and the user is no longer root.

## G. It does not start

| Sign | Cause |
|---|---|
| Ends at once, no log | Wrong settings, and the logger was not ready yet. Start it by hand in the image, and look at the output |
| `You must install or update .NET to run this application` | The image has another version than the target. Compare `runtimeconfig.json` with the tag |
| `Unable to resolve service for type ...` | Not registered. With `ValidateOnBuild`, the test finds it, and not the customer |
| Works locally, 404 behind the proxy | Base path, and `UseForwardedHeaders` with the known proxy |
| Endless way to the login | The program believes that it runs on http. The same |
| Certificate errors only in the container | The image has no roots of your company. Put them into the image, and don't switch the check off |
| Slow first call | Code is made while running. ReadyToRun, or warm up before the readiness check is green |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
