# Slow, and not obvious why

## Since last night

| Look | Because |
|---|---|
| Has the plan changed? | Estimate has passed a border. Statistics after a large load |
| Much more data? | A customer has imported 2 million rows |
| New release, other values? | Last year's filter was `status = 'open'`, now `<> 'done'` |
| Somebody blocks? | It does not calculate, it **waits**. `wait_event`, locks |
| Something else on the machine? | Backup, backfill, report |
| Index gone or invalid? | Migration broken off |

First question always: does it work, or does it wait?

## The index is not used

1. Too many rows match. Then reading everything is really faster. Above some percent
2. Function or other type around the column
3. Wrong order of columns
4. Statistics are old
5. Table is small
6. It is invalid (`indisvalid = false`)

Do not force it. With `SET enable_seqscan = off` in a **trial** you see whether it would really be faster.

## Sometimes slow

- Other values: customer A has 10 orders, customer B has 900,000. Take both for the trial
- Plan is kept for prepared queries: good for A, bad for B. PostgreSQL: `plan_cache_mode`, SQL Server: parameter sniffing
- Memory is cold in the morning
- Waits for locks at certain times

Record it, so that you see the plan of the slow moment: `auto_explain`, Query Store.

## Fast alone, slow under load

Too few connections, too many, locks, disk. That is no matter of the query. Look at the number at the same time. See `capacity-planning`.

## Fast in the database, slow in the program

How many rows come over? Is it asked 300 times? Does the ORM load things along? Log all queries for **one** page, and count.

## Faster, and wrong

`LEFT JOIN` became `JOIN`, rows are missing. `UNION` became `UNION ALL`, doubles. `NOT IN` with empty values gave nothing before, and now it does: then the old one was **wrong**. Say it, do not hide it.

## Not possible any further

Count what is really asked for. 400 million rows summed up in 50 ms: not by tuning. Calculate before, show fewer, or other storage. And ask: who reads the report? More than once it was nobody.

## Tuned away

A year later slow again. Without a note, nobody knows why the strange line is there. A comment with a reason, and a check for the time of the ten most important ones.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
