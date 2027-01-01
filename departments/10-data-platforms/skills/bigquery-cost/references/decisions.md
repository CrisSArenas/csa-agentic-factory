# Decisions about BigQuery cost

Prices here are list prices in US dollars for `us-central1`, read on the date at the end. Other regions cost more or less. Use them for the method, and your own for the decision.

## On-demand or editions?

| | On-demand | Standard | Enterprise | Enterprise Plus |
|---|---|---|---|---|
| You pay for | Bytes read | Slots switched on | Same | Same |
| List price | $6.25 for each TiB, the first TiB a month is free | $0.04 a slot hour | $0.06 | $0.10 |
| Compute | About 2,000 slots, shared by the project, not promised | Up to 1,600 for each reservation, no baseline | Baseline plus autoscaling | Same |
| Row and column rules, materialized views, BigQuery ML | Yes | **No** | Yes | Yes |
| Assign to | Nothing | Single projects | Projects, folders, organization | Same |
| Slot commitment | No | No | 1 or 3 years | 1 or 3 years |

**The key number is slot hours for each TiB.** Price for a TiB divided by price for a slot hour is the break-even:

```
Enterprise:       6.25 / 0.06 = about 104 slot hours for each TiB
Standard:         6.25 / 0.04 = about 156
Enterprise Plus:  6.25 / 0.10 = about 63
```

- **Below** it, the work reads much and computes little. Slots are cheaper.
- **Above** it, the work reads little and computes much. On-demand is cheaper.

Use the slot hours that would be **billed**, not the ones used. The autoscaler always switches on more than is used. Script 4 makes this estimate.

**You can mix.** Each project in each region has its own choice. Typical result: the steady nightly work on slots, and people who explore on on-demand with a quota.

## Which size?

```
How long may the most important job take?
  -> test it with a maximum of 100, then 200, then 400 slots
  -> take the smallest one that is in time
```

| Setting | Use it when | Cost |
|---|---|---|
| Baseline 0, a maximum | Work in waves, nights and weekends are quiet | Nothing when idle. The start can be slower when the region is busy |
| Baseline above 0 | Something must start at once, all day | Every second, used or not |
| Lower maximum | Many short queries wake too many slots | Queries take longer, and the minute is used better |
| Fluid scaling | The same problem, and a shorter pause is allowed | No minimum of one minute. It must be switched on for each reservation |
| Commitment | The baseline was needed all day for three months (rule of thumb) | Bound for the whole term, in steps of 50 |

Buy a commitment for the **lowest** constant level you can see, not for the average. It covers baseline slots, never autoscaling. Discounts on spending for one or three years exist for all editions, and also bind you.

## Logical or physical storage?

| | Logical (default) | Physical |
|---|---|---|
| Measured | Uncompressed size | Compressed size on disk |
| Active, for each GiB a month | About $0.023 | About $0.040 |
| Long-term, after 90 days without changes | About $0.016 | About $0.020 |
| Time travel (2 to 7 days) and fail-safe (7 days) | Included | **Paid extra, at the active price** |
| Query cost | No difference. On-demand always counts logical bytes | |

With these prices, physical wins when active data shrinks by more than about **1.7** times, old versions included, and long-term data by more than about **1.25** times.

- Append-only event data: usually physical.
- Staging that is rebuilt every night: usually logical. In physical, put it in its own dataset with time travel of 2 days.
- The choice is for one dataset. A change takes 24 hours to start, and you are bound for 14 days.

## Which limit stops what?

| Limit | Works for | Stops? | Trap |
|---|---|---|---|
| `maximum_bytes_billed` in a query | On-demand, one query | Yes, before it runs, without cost | It compares the estimate. On clustered tables that is too high |
| Project quota `QueryUsagePerDay` | On-demand | Yes, for **everybody** in the project | Resets at midnight Pacific Time. It is approximate |
| User quota `QueryUsagePerUserPerDay` | On-demand | Yes | One number for all users and service accounts |
| Maximum of a reservation | Editions | It caps the money, and queries wait | Users call it "slow" |
| Project caps in a reservation | Editions, one project against others | Slows down or queues | At least 100 slots, and approximate |
| Budget in Cloud Billing | Everything | **No**, it sends messages | Late by hours |

**Setting a quota:** take the busiest normal day of the last 60, and double it. Put pipelines in their own project, so a limit for people cannot stop them.

## Checked

Checked on 2026-12-31: [prices](https://cloud.google.com/bigquery/pricing), [editions](https://docs.cloud.google.com/bigquery/docs/editions-intro), [slots and autoscaling](https://docs.cloud.google.com/bigquery/docs/slots), [reservations](https://docs.cloud.google.com/bigquery/docs/reservations-workload-management), [estimate and control](https://docs.cloud.google.com/bigquery/docs/best-practices-costs), [quotas for users](https://docs.cloud.google.com/bigquery/docs/custom-quotas), [limits](https://docs.cloud.google.com/bigquery/quotas), [storage billing](https://docs.cloud.google.com/bigquery/docs/datasets-intro), [time travel](https://docs.cloud.google.com/bigquery/docs/time-travel), and the views for [jobs](https://docs.cloud.google.com/bigquery/docs/information-schema-jobs), [job timeline](https://docs.cloud.google.com/bigquery/docs/information-schema-jobs-timeline), [reservation timeline](https://docs.cloud.google.com/bigquery/docs/information-schema-reservation-timeline) and [table storage](https://docs.cloud.google.com/bigquery/docs/information-schema-table-storage).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
