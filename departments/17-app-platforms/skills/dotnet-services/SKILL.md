---
name: dotnet-services
description: "Builds and repairs .NET and C# services with ASP.NET Core: structure, dependency injection lifetimes, async, EF Core, HttpClient, options, background work, memory, containers, tests and upgrades from .NET Framework or older versions. Use for deadlocks with .Result, captive dependencies, slow EF queries, socket or port exhaustion, high memory, 'A second operation was started on this context', or planning a .NET upgrade."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# .NET services

.NET gives you a quick and complete box of tools, and a compiler that warns well, if you let it. Three things cause most faults: somebody waits in the wrong way (`.Result`), something lives longer than it should (a scoped thing in a singleton), and EF Core asks more than one believes.

## When to use

- New or old services in C# with ASP.NET Core
- Hanging, deadlocks, thread pool, memory
- EF Core, HttpClient, background work
- Upgrades, leaving .NET Framework
- For SQL Server itself use `sqlserver-operations`. For Windows servers use `windows-server`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, building, tests, `dotnet-counters` | Memory pictures in production: they stop the process, and contain secrets and customers |
| | Upgrades, migrations of the database |

`BinaryFormatter` is gone, and that is right. No secrets in `appsettings.json`: user secrets for development, an identity or a store for the rest.

## Steps

### 1. Ground

`dotnet --info`, `global.json`, `TargetFramework`, end of support. `dotnet build -warnaserror`, `dotnet test`. Green?

### 2. Settings for the whole solution

```xml
<!-- Directory.Build.props -->
<PropertyGroup>
  <Nullable>enable</Nullable>
  <TreatWarningsAsErrors>true</TreatWarningsAsErrors>
  <AnalysisLevel>latest-recommended</AnalysisLevel>
  <ImplicitUsings>enable</ImplicitUsings>
  <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>
</PropertyGroup>
```

Old solution: warnings as errors only for new projects first.

### 3. Structure

One project for the service, folders by **subject**. Minimal APIs or controllers: one of both. Logic knows nothing of HTTP. Not seven projects for 2,000 lines.

### 4. How long does it live?

| | For |
|---|---|
| Singleton | Without state, or safe for many threads |
| Scoped | One request: `DbContext`, unit of work |
| Transient | Small, cheap |

A scoped thing in a singleton lives forever. Turn on the check: `ValidateScopes` and `ValidateOnBuild`. In background services: an own scope for each round.

### 5. Async until the end

`await`, never `.Result`, `.Wait()`, `GetAwaiter().GetResult()`. No `async void`, except at events. `CancellationToken` from the top to the database. `ConfigureAwait(false)` only in libraries.

### 6. EF Core

- Reading: `AsNoTracking()` and `Select` into a small record. Not complete entities
- Look at the questions: `LogTo`, or `ToQueryString()`
- Several lists with `Include`: `AsSplitQuery()`
- Writing many: `ExecuteUpdateAsync`, `ExecuteDeleteAsync`
- One `DbContext` is for **one** thing at a time
- Migrations as a script, read, as an own step. Not at the start of the program

### 7. HTTP to others

`IHttpClientFactory`, with end times and the standard resilience (`AddStandardResilienceHandler`). Not `new HttpClient()` for each call.

### 8. Settings

`IOptions<T>` with check, and `ValidateOnStart()`. Wrong settings: it does not start.

### 9. Logs and numbers

`ILogger` with templates, **not** with `$"..."`. Source-generated `LoggerMessage` for frequent ones. OpenTelemetry. `/health/live` and `/health/ready`.

### 10. Prove it

`WebApplicationFactory` for the web layer, Testcontainers for the real database (not the InMemory provider). Then a little load with `dotnet-counters monitor`: queue of the thread pool, GC, exceptions.

## Done when

- No warning, tests green with the real kind of database
- `ThreadPool Queue Length` stays near 0 under load
- Each important way has a known number of SQL commands
- The version has support for at least a year more

## Common mistakes

- `catch (Exception ex) { throw ex; }`. The place is lost: `throw;`.
- `DateTime.Now`. `DateTimeOffset.UtcNow`, or `TimeProvider`, which can be tested.
- `IQueryable` given out of the service. Somebody hangs a `.ToList()` on it before the filter.
- A repository around EF around a repository.
- `Task.Run` in a controller "to be quicker".
- `double` for money.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Versions, libraries, leaving .NET Framework, native |
| [references/failures.md](references/failures.md) | Messages, threads, memory, EF, network |
| [references/example.md](references/example.md) | Processor at 8%, and nothing works |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
