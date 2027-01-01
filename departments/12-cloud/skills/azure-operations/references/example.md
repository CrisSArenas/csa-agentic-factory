# Example: every day at 10:04

*Made up. The arithmetic is real.*

## 1. The complaint

> "Our app hangs every morning at four minutes past ten, for three or four minutes. Then it is good again. Since two weeks."

App Service with two copies, Azure SQL, one storage account. Nobody has changed anything.

## 2. Does it fit?

```kusto
requests | where timestamp between (datetime(2026-05-04 09:55) .. datetime(2026-05-04 10:15))
| summarize n = count(), failed = countif(success == false), p95 = percentile(duration, 95) by bin(timestamp, 1m)
```

| Time | Requests | Failed | p95 |
|---|---|---|---|
| 10:02 | 610 | 0 | 180 ms |
| 10:04 | 640 | 212 | 30,000 ms |
| 10:06 | 590 | 301 | 30,000 ms |
| 10:08 | 620 | 0 | 190 ms |

30,000 ms exactly: that is not a time, that is a **patience**.

## 3. What does it wait for?

`dependencies`, by target:

| Target | p95 before | p95 at 10:05 |
|---|---|---|
| SQL | 12 ms | 14 ms |
| Storage | 20 ms | 21 ms |
| `api.parcel.example` | 90 ms | **30,000 ms** |

Is the parcel service down at 10:04? We ask them. "No. And from you, nothing arrives at that time."

So the connections do not even get out.

## 4. SNAT

Metric "SNAT Connection Count", split by state: at 10:04 it rises, and `Failed` is above 0. Each copy has 128 ports for each target address, as a promise.

Who makes so many connections to the same address? At 10:00, a report begins. It asks the parcel service for the state of each open parcel: about 1,900. And in the code:

```csharp
foreach (var parcel in open) {
    using var client = new HttpClient();        // a new connection for each
    var state = await client.GetAsync(url + parcel.Id);
}
```

Closed connections keep their port for 4 minutes more.

```
128 ports are used up after 128 parcels.
Then it waits up to 4 minutes, until the first ones are free again.
The shop uses the same way out, and the same target. It waits too.
```

"For three or four minutes" fits exactly.

## 5. But why since two weeks?

Activity log: nothing. Releases: nothing. The number of open parcels each day:

| | Open at 10:00 |
|---|---|
| Three weeks ago | 110 |
| Two weeks ago | 340 |
| Today | 1,900 |

The code was wrong for two years. Below 128, nobody saw it. Since the strike at the parcel service, more remain open. So "nobody has changed anything" was true. The **world** had changed.

## 6. Repair

**Today**, with a yes: the report runs at 5:00. Nobody is there. One setting, 10:40.

**This week:** one `HttpClient` for all (through `IHttpClientFactory`), and one question for 100 parcels: 19 calls instead of 1,900.

**Not now:** NAT gateway with 64,512 ports. It would have hidden the mistake until the number is large enough. But it comes with the next change of the network, as a reserve.

| | Before | After |
|---|---|---|
| Connections for the report | 1,900 | 1 to 4, used again |
| Duration of the report | 9 min | 6 s |
| Failed requests at 10:04 | 212 + 301 and more | 0, for 10 days |

## 7. The alarm

"SNAT, failed connections > 0", for 5 minutes. And one for the patience: p95 of each foreign service above 5 seconds. And the patience itself: 30 seconds is longer than any person waits. Now 3 seconds, then "state of the parcel is not available at the moment".

## What to notice

- Exactly 30,000 ms is a setting, and not a speed.
- The others said "nothing arrives", and that was the key.
- "Nothing was changed" and "since two weeks" were both true.
- The larger pipe was offered first by everybody. It would have repaired nothing.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
