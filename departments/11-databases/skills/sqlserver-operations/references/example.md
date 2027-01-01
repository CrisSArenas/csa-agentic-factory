# Example: invoices need 40 seconds since this morning

*Made up. The arithmetic is real.*

## 1. The report

> "Opening invoices is terribly slow since about 8 o'clock. Nothing was released. IT rebuilt the indexes last night, as every night."

## 2. Waits, one minute

| wait_type | waits | wait_ms | percent |
|---|---|---|---|
| `PAGEIOLATCH_SH` | 91,000 | 1,410,000 | 71 |
| `CXPACKET` | 12,400 | 320,000 | 16 |
| `SOS_SCHEDULER_YIELD` | 60,100 | 88,000 | 4 |

It reads from disk. Someone proposes faster disks. But 1,410,000 ms / 91,000 waits is **15 ms** for each read. That is not great, and was the same last week. So the disks are not slower. There are more reads.

No `LCK` waits, so nobody blocks.

## 3. Query Store

| query | plans | runs | avg_ms | best plan | worst plan | reads per run |
|---|---|---|---|---|---|---|
| `dbo.GetInvoices` | 2 | 6,200 | 8,400 | 18 | 9,350 | 410,000 |

Two plans, and one is 500 times slower. The slow one exists since 08:02.

| | Plan A, until yesterday | Plan B, since 08:02 |
|---|---|---|
| Way | Search by customer, then lookups | Scan of the whole table, hash join |
| Compiled for customer | 3391 (40 invoices) | **17** (610,000 invoices, the largest) |

## 4. What happened

The rebuild at night updated the statistics. So all plans for this table were thrown away. The first one in the morning was customer 17. For this one, a scan is right. Then the same plan served 6,200 calls of small customers.

It is chance who comes first. That explains why it "sometimes repairs itself".

## 5. The choice

| Option | For | Against |
|---|---|---|
| Clear the plan cache | Quick | All queries compile again, and tomorrow it can happen again |
| Force plan A | Quick, one query | Customer 17 would do 610,000 lookups: minutes |
| `OPTION (RECOMPILE)` | Right for everyone | 6,200 compilations in two hours are fine. In the busiest hour there are 90,000 |
| **A better index** | One plan that is good for all | Must be built, and costs on each write |

**Now**, with a yes from the owner: force plan A, because customer 17 opens invoices only at the end of the month. **This evening**: the index.

```sql
create index ix_invoices_customer_date
  on dbo.invoices (customer_id, invoice_date desc)
  include (number, total, status)
  with (online = on);
```

The procedure shows the newest 50. With this index, both customers need a search and 50 rows. No scan, and no lookups.

Afterwards we took the force away. Otherwise, the old plan would have stayed, and the new index would not have been used.

## 6. Three customers

| Customer | Invoices | Plan B | Plan A | New index |
|---|---|---|---|---|
| 3391 | 40 | 9,300 ms | 18 ms | 2 ms |
| 17 | 610,000 | 9,900 ms | 184,000 ms | 3 ms |
| 5 | 0 | 9,300 ms | 1 ms | 1 ms |

## 7. One day later

| | Before (plan B) | After |
|---|---|---|
| Average | 8,400 ms | 2 ms |
| Reads per run | 410,000 | 7 |
| Share of `PAGEIOLATCH_SH` | 71% | 12% |

And the nightly job now looks at the page density first, and rebuilds only what needs it. Statistics are still updated.

## What to notice

- "Nothing was released" was true. The nightly rebuild was the change.
- The waits said "disk". The cause was one plan.
- The quick repair was chosen with a look at **who** it would harm.
- The force was removed. A forgotten force is the next riddle.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
