# Example: processor at 8%, and nothing works

*Made up. The arithmetic is real.*

## 1. The complaint

> "At 9:00 each day, the program stands still for five minutes. Then it goes by itself. Processor 8%, memory fine, database bored. We have already bought a larger server."

ASP.NET Core, 8 cores, .NET 8 (without support since November).

## 2. Counters at 9:02

| | 8:50 | 9:02 |
|---|---|---|
| Requests running | 9 | 640 |
| Threads in the pool | 14 | 61, +1 or 2 each second |
| **Queue of the pool** | 0 | 1,900 |
| Processor | 6% | 8% |

Not too little power. Too few **threads**, and they all wait.

## 3. Where do they stand?

```
dotnet-stack report
  52 of 61:  TenantMiddleware.Invoke -> SettingsClient.Get -> Task.Result
```

```csharp
public Settings Get(string tenant) =>
    _http.GetFromJsonAsync<Settings>($"/settings/{tenant}").Result;
```

It is called in **each** request. Normally quick: 5 minutes in the cache. And at 9:00?

The cache was filled at the start, for all tenants at once: at 6:00 by the nightly restart. Each entry lives 180 minutes. So at 9:00 exactly, all 400 run out at the same moment.

## 4. Calculated

```
Threads at the beginning: 8 (one for each core)
Each waits 0.3 s for its answer. But the answer itself needs a thread to be worked on.
This thread comes from the same pool. It is empty.
The pool gives 1 to 2 new ones each second.
640 waiting / about 2 a second = 320 s
```

320 seconds: a good five minutes. That is exactly what they see. And "then it goes by itself", because then there are enough threads.

The larger server with 16 cores would have begun with 16 threads instead of 8.

## 5. Repair

```csharp
public async ValueTask<Settings> GetAsync(string tenant, CancellationToken ct) =>
    await _cache.GetOrCreateAsync($"settings:{tenant}",
        async token => await _http.GetFromJsonAsync<Settings>($"/settings/{tenant}", token)
                       ?? throw new SettingsMissingException(tenant),
        new HybridCacheEntryOptions { Expiration = Minutes(160, 200) }, cancellationToken: ct);
```

- `await` until the end. The middleware was async already, only this one line not
- `HybridCache`: if 300 ask for the same, only **one** asks the service
- Random time between 160 and 200 minutes

Found with the analyzer for blocking calls, and repaired: 11 further places. Two of them in a constructor. There it cannot be async: loading moved to the start of the program.

## 6. Trial

Test environment: cache emptied, 640 requests at once.

| | Before | After |
|---|---|---|
| Until all are ready | 318 s | 1.1 s |
| Calls to the service for settings | 640 | 400 |
| Most threads | 420 | 19 |

318 in the trial, 320 calculated. So the cause is understood.

## 7. And

- Larger server: given back
- .NET 10: an own pull request, one day. Nothing broke
- In the pipeline: blocking calls are errors now
- Alarm: queue of the pool above 100 for 30 seconds. And **why** is there a restart each night? Nobody knew. Since 2021. Taken out, and watched for two weeks: nothing happened

## What to notice

- "Goes by itself after five minutes" was the best hint. It can be calculated.
- Processor low, requests high: look at what **waits**.
- The nightly restart had put 400 clocks to the same minute.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
