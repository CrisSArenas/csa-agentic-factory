# Decisions about Snowflake cost

Facts were checked on 2026-12-31 in the [official docs](https://docs.snowflake.com). Look them up again before you use them in a contract or a forecast.

## How warehouses are billed

| Fact | Value |
|---|---|
| Unit | Per second, with at least 60 seconds for each start |
| Credits per hour, first generation | X-Small 1, Small 2, Medium 4, Large 8, X-Large 16, 2X-Large 32, 3X-Large 64, 4X-Large 128, 5X-Large 256, 6X-Large 512 |
| Second generation | The default for new standard warehouses where the region has it. The rate is not in the docs pages. Look in the Service Consumption Table of your contract |
| Adaptive warehouses | Billed by query, with no size and no suspend setting. Enterprise edition, some regions only |
| More clusters | Each running cluster costs the full rate of its size |
| Making it larger while running | The extra part is billed for at least one minute |
| Cloud services | Free up to 10% of the day's warehouse credits. Only the part above is billed |

Sources: [compute cost](https://docs.snowflake.com/en/user-guide/cost-understanding-compute), [sizes](https://docs.snowflake.com/en/user-guide/warehouses-overview), [generation 2](https://docs.snowflake.com/en/user-guide/warehouses-gen2), [adaptive](https://docs.snowflake.com/en/user-guide/warehouses-adaptive).

## Which auto-suspend?

The default is 600 seconds. Snowflake checks about every 30 seconds, so very exact values make no sense.

| Work | Start with | Reason |
|---|---|---|
| Scheduled loads, one after another | 60 s | Nobody benefits from the cache after the last job |
| Dashboards with many users | 300 s, then measure | The local cache makes the next click faster |
| People who explore data | 120 to 300 s | Pauses for thinking are short |
| Jobs every 2 to 3 minutes | Put them together, or keep it on | Starting again and again costs 60 seconds each time |
| `0` or empty | Only with a written reason | It never stops |

**Calculate it.** Cost of one pause = the smaller of (pause, suspend time) x rate. If most pauses are longer than the suspend time, a shorter one saves money.

## Larger, smaller, or more clusters?

```
Do queries wait in line (queued_overload_time)?
|-- yes -> Are they many small ones?      -> more clusters
|          Is one huge query blocking?    -> its own warehouse
`-- no  -> Is there remote spilling?
           |-- yes -> can the query read less or work in parts?
           |          |-- yes -> do that first
           |          `-- no  -> one size larger, then compare credits per run
           `-- no  -> one size smaller, then compare credits per run
```

Compare **credits per run**, not time. Example: 40 minutes on X-Large (16 per hour) is 10.7 credits. The same job in 55 minutes on Large (8 per hour) is 7.3 credits.

Scaling policy: `STANDARD` starts a cluster as soon as queries wait. `ECONOMY` waits until there is work for about 6 minutes. Use `ECONOMY` for loads, and `STANDARD` for people.

## One warehouse or many?

| Separate them when | Keep them together when |
|---|---|
| The work has different rhythms, such as loads and dashboards | They have the same rhythm and the same size |
| One team must not slow down another | The warehouses are mostly idle |
| You need to see the cost by team | A tag can already show that |

Many small idle warehouses cost more than one busy one. Ten of them that each start for 5 seconds pay for 60 seconds ten times.

## Which control for what?

| Control | Covers | Does not cover | Can it stop work? |
|---|---|---|---|
| Resource monitor | Credits of warehouses | Serverless features and AI services | Yes: notify, suspend, or suspend immediately |
| Budget | The whole account or chosen objects, also serverless and AI | Storage is not in the list of supported items | No, it sends messages |
| `STATEMENT_TIMEOUT_IN_SECONDS` | One query. Default 172,800 (2 days) | Many short ones | Yes, it cancels that query |
| `STATEMENT_QUEUED_TIMEOUT_IN_SECONDS` | Waiting time. Default 0 (no limit) | Running time | Yes |

Good to know:

- Only `ACCOUNTADMIN` can create a resource monitor.
- `SUSPEND` lets running queries finish. `SUSPEND_IMMEDIATE` cancels them, and users see errors.
- A budget is refreshed every few hours. It is not an emergency brake.
- When the timeout is set for the session and for the warehouse, the lower one that is not zero wins.

Sources: [resource monitors](https://docs.snowflake.com/en/user-guide/resource-monitors), [budgets](https://docs.snowflake.com/en/user-guide/budgets), [parameters](https://docs.snowflake.com/en/sql-reference/parameters).

## Storage: how long to keep old versions?

| Table | Time Travel | Fail-safe | Use for |
|---|---|---|---|
| Permanent | 0 to 90 days on Enterprise, 0 to 1 on Standard | 7 days, cannot be changed | Data you cannot rebuild |
| Transient | 0 or 1 day | none | Data you can rebuild from the source |
| Temporary | 0 or 1 day | none | Data for one session |

A table that is completely rewritten every day, with 7 days of Time Travel, keeps about 7 old copies, and then 7 more in fail-safe. Make such tables transient **if** they can be rebuilt. Ask the owner first, because you lose the last rescue.

## Settings to propose

These change things. Show them to the owner, and run them only after a yes.

```sql
alter warehouse bi_wh set auto_suspend = 120 auto_resume = true;
alter warehouse bi_wh set statement_timeout_in_seconds = 1800;

create resource monitor team_bi with credit_quota = 500 frequency = monthly start_timestamp = immediately
  triggers on 75 percent do notify
           on 100 percent do suspend;
alter warehouse bi_wh set resource_monitor = team_bi;
```

Write down the old values first: `show warehouses;` and `show parameters for warehouse bi_wh;`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
