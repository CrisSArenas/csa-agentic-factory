# .NET decisions

## Versions

State of 2027-01-01.

| | Support until | |
|---|---|---|
| .NET 10 (LTS) | 14 November 2028 | The normal choice for new things |
| .NET 11 | 14 November 2028 | Newest since November 2026. Async runs in the runtime itself: cleaner stack traces. Needs newer processors |
| .NET 8, 9 | **Ended** on 10 November 2026 | Move now |
| .NET Framework 4.8 | With Windows | No new things. Leave it step by step |

Each November a new one. Upgrading by one step: mostly a day, change the number, tests, read the list of breaking changes.

## Out of .NET Framework

1. What depends on Windows? WCF (client: fine, server: CoreWCF or gRPC), Web Forms (no way: build new), `System.Web`, registry, COM
2. Libraries first: target both (`net48;net10.0`)
3. Beside the old one: YARP in front, page after page to the new one
4. Login shared by both for the time of the move (`SystemWebAdapters`)
5. The GitHub Copilot modernization tools or the Upgrade Assistant do the boring part. Read what they did

## Which library?

| Need | First |
|---|---|
| JSON | `System.Text.Json`, with source generation |
| Validation | Data annotations with the built-in check, or FluentValidation |
| Background | `BackgroundService` with a channel. With a plan and surviving: Hangfire, Quartz |
| Messages | MassTransit (license has changed with v9: look at it), Wolverine, or the SDK of the queue |
| Mapping | By hand. AutoMapper is also paid now for companies, and hides mistakes |
| Mocks | NSubstitute. Few of them |
| Local world with database and queue | Aspire |

Several known libraries have changed from free to paid. Look at the license **before** each upgrade.

## EF Core, or Dapper?

EF Core for writing and normal reading. Dapper or `SqlQuery<T>` for difficult reports. Both together is fine. No own "generic repository" in front: `DbSet` is one.

## Minimal API, or controllers?

New and small: Minimal API with groups and typed results. Large with many conventions, or the team knows it: controllers. Speed is no reason for most.

## Native (AOT)?

Starts in some milliseconds, little memory. But: no reflection as you like, and not each library works. For functions, small tools, sidecars. Not for a normal service with EF.

## Settings of the GC in containers

Server GC takes memory for speed, one heap for each core. Many small pods: Workstation GC, or `DOTNET_GCConserveMemory`. Newer versions adapt by themselves (DATAS). Set a limit for the container, and the GC keeps to 75% of it.

## Checked

Checked on 2027-01-01: [support of .NET](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core), [what is new in .NET 11](https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-11/overview), [good habits for ASP.NET Core](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/best-practices), [quick questions with EF Core](https://learn.microsoft.com/en-us/ef/core/performance/efficient-querying), [Aspire](https://aspire.dev/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
