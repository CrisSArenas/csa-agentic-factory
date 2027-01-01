# Example: the shop stands still at 11:04

*Made up. Outputs are shortened.*

## 1. What we see

Every page hangs. The app logs `Too many connections`. A colleague proposes to raise `max_connections` from 400 to 2,000, or to restart.

We do neither yet. 400 connections that **wait** become 2,000 that wait.

## 2. First look, one minute

`scripts/1_overview.sql`: `Threads_connected` 400, `Threads_running` 391. The processor is at 6%.

Many run, and nobody works. So they wait. This is a lock, and not load.

## 3. Who is at the start of the line?

`scripts/2_locks.sql`:

**Part A, row locks:** nothing.

**Part B, metadata locks:**

| waiting | waits for | blocked by | blocker's state |
|---|---|---|---|
| 388 sessions: `SELECT ... FROM orders` | read | 7712 | waiting |
| 7712: `ALTER TABLE orders ADD COLUMN gift ...` | exclusive | **5120** | `Sleep` |

**Part C, old transactions:**

| pid | open since | rows changed | user | running now |
|---|---|---|---|---|
| 5120 | 3 h 12 min | 0 | `report` | nothing |

Now the story is clear. A reporting tool opened a transaction at 7:52, read from `orders`, and never closed it. That harmed nobody. At 11:04, a release started an `ALTER`. It waits for 5120. And everyone who came after waits behind the `ALTER`.

## 4. The choice

| Option | Effect |
|---|---|
| Restart | Ends everything, and the cache is empty. The shop is slow for an hour |
| End 5120 | The `ALTER` starts, and holds the table for a moment. Then everything continues |
| **End 7712, the `ALTER`** | Everybody continues at once. Nothing is lost. The change is made later |

With a yes from the owner: `KILL 7712`. At 11:09 all pages answer. `Threads_running` is 9.

After that, 5120. It changed 0 rows, so there is nothing to undo, and ending it is quick. If it had changed 4 million rows, we would have waited.

## 5. Doing the change properly

```sql
set session lock_wait_timeout = 5;
alter table orders add column gift tinyint not null default 0, algorithm=instant;
```

It took 40 milliseconds. Had somebody held the table, it would have failed after 5 seconds, and not stopped the shop for 5 minutes.

## 6. Not again

| Cause | Repair | How we tested it |
|---|---|---|
| The release tool waits for a lock without an end | It sets `lock_wait_timeout = 5`, and tries three times | We held a lock on purpose. It gave up, and the shop went on |
| The reporting tool leaves transactions open | `autocommit`, and a time limit for its user | The list of old transactions stays empty |
| Nobody noticed a transaction of 3 hours | An alert above 10 minutes | It came after 10 minutes in the test |

## The report

> **Cause:** an `ALTER TABLE` waited for a forgotten read transaction. All queries on `orders` then waited behind it.
> **From 11:04 to 11:09.** No data was lost.
> **Not the cause:** the number of connections. It was the result.
> **Not checked:** whether other tools leave transactions open too. That is a task for this week.

## What to notice

- High `Threads_running` with a quiet processor means waiting.
- The blocker was asleep, and had changed nothing. It is invisible if you look only at running queries.
- Ending the right session was step one. The short timeout is what prevents the next time.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
