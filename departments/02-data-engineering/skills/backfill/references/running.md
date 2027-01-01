# Running it

## The record

```sql
CREATE TABLE backfill_runs (
  job TEXT, piece DATE, state TEXT,          -- waiting, running, checked, failed
  rows_before BIGINT, rows_after BIGINT, sum_before BIGINT, sum_after BIGINT,
  started_at TIMESTAMP, ended_at TIMESTAMP, note TEXT,
  PRIMARY KEY (job, piece)
);
```

Fill it with **all** pieces first. Then the program always takes the next waiting one. Stop: after the present one. Continue: simply start again. And everybody can see how far it is.

```
while piece := next_waiting(job):
    wait_until_calm()                # delay of copies, time, load
    mark(piece, "running")
    before = measure(piece)
    replace(piece)                   # same function as in the daily run, one transaction
    after = measure(piece)
    mark(piece, "checked" if explained(before, after) else "failed")
    if failed: stop
```

## Size of a portion

By time, and not by number: 10 seconds in a database of an app, 5 to 15 minutes in a warehouse. Begin small, double it as long as nobody notices it.

In a live database by key, and not with `OFFSET`:

```sql
UPDATE orders SET country = 'ES'
WHERE id > :last AND id <= :last + 5000 AND country IS NULL;
```

Each portion its own transaction. In PostgreSQL leave time for `VACUUM`, otherwise the table doubles.

## Calm?

| Look at | Pause if |
|---|---|
| Response of the app (95 of 100) | 20% above usual |
| Delay of copies | above 5 s |
| Long locks | any |
| Warehouse | own small warehouse or slots, so that nobody waits |

## Beside the daily run

Who wins, if both write into the same piece? Simplest: the backfill ends at the day before yesterday. The daily run does the rest with the new code, which is **already** live. First new code for new data, then the old ones.

Filling new columns: first the program writes the new column for all new rows. Then fill the old ones. In the other order, holes remain.

## New beside old

For much, or for important things, do not change in place: write into `orders_v2`, compare in peace, then exchange in one step. Costs space, saves nerves.

## Time and money

Trial: 1 day = 4 minutes. 99 days = 6.6 hours, one after the other. Four at the same time: 1.7 hours, if they do not touch each other. In a warehouse: estimate bytes for a piece before, times number.

## Somebody must be there

At the beginning, and for the first tenth. Then it runs by itself, stops by itself at the first unexplained thing, and says so.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
