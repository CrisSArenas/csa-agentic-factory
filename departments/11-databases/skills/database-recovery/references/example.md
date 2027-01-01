# Example: 212,000 orders are gone

*Made up. The arithmetic is real. PostgreSQL 17, 800 GB.*

## 10:58, a call

> "I wanted to delete test orders. I forgot the WHERE. The command is finished."

## 10:58 to 11:05: change nothing, save everything

| Step | Result |
|---|---|
| **The time** | The shell history says 12:41:57. The person is in UTC+2. So **10:41:57 UTC** |
| Is the transaction open? | No, committed |
| Delayed replica? | There is one, with 1 hour of delay. It would reach the mistake at **11:41:57** |
| Stop it | `SELECT pg_wal_replay_pause();` on the delayed replica, at 11:02 |
| Protect the past | The job that deletes old WAL files is stopped |
| The app | It stays on. New orders come in. Only the page "my orders" is switched off |

The delayed replica saves us hours. Without it, this would be the way: base backup from last night plus logs, about 2 hours (see the calculation in `decisions.md`).

## Which rows?

The `DELETE` hit the table `orders` with 212,000 rows. Before that, `ON DELETE CASCADE` was set for `order_lines`. So these are gone too: 655,000 rows. The person did not know that. **Always look at what depends on the table.**

Payments are in another table without a cascade. They are still there, and point to nothing.

## 11:10: to the exact moment

On the delayed replica, we let it continue until shortly before the mistake:

```
recovery_target_time = '2026-05-04 10:41:50+00'
recovery_target_action = 'pause'
```

After a restart it stops there. We look:

| Check | Result |
|---|---|
| Orders | 212,000 |
| Newest order | 10:41:44 |
| Five known orders from mails | There, with the right sums |

## The rule for each table

Since 10:41:57, people have continued to work: 340 new orders.

| Table | Rule |
|---|---|
| `orders` | Copy back all rows whose id does not exist today |
| `order_lines` | The same |
| `payments` | Do not touch. They were never deleted |
| Counters | The sequence continued. New ids are higher. Nothing collides |

Switching the whole database back would have lost 340 orders and their payments. So we copy.

## 11:40: a rehearsal, then for real

First on a copy. There, something is found: a trigger on `orders` sends a **mail** for each new row. 212,000 customers would have got "Thank you for your order".

For the real run, the trigger is off for this one session:

```sql
begin;
set local session_replication_role = replica;   -- no triggers and no foreign key checks in this transaction
insert into orders select * from rescue.orders r
  where not exists (select 1 from orders o where o.id = r.id);
-- 212000 rows
insert into order_lines select * from rescue.order_lines r
  where not exists (select 1 from order_lines l where l.id = r.id);
-- 655000 rows
```

Because foreign keys are not checked in this mode, we check them by hand before the end: lines without an order: 0. Payments without an order: 0. Then `commit`, at 12:04.

## The check

| | Before the mistake | After the repair |
|---|---|---|
| Orders | 212,000 | 212,340 |
| Sum of all orders | 18,904,212.40 | 18,904,212.40 + 31,077.10 of the new ones |
| Lines without an order | 0 | 0 |

The owner looked at ten orders of customers who had called.

## The bill

| | |
|---|---|
| Page "my orders" was off | 11:03 to 12:10, 67 minutes |
| Lost for good | Nothing |
| Close call | The delayed replica had 40 minutes left when we stopped it |

## What was changed

1. People have reading rights only. Writing goes through a second login with a time limit.
2. `ON DELETE CASCADE` on `orders` was removed. Deleting now fails loudly.
3. Cleaning test data is a reviewed script with a count before the delete.
4. The guide now begins with: "Pause the delayed replica." It was on page 4.

## What to notice

- The most valuable action took ten seconds: pausing the replica.
- The time zone would have made it two hours wrong.
- The rehearsal prevented 212,000 wrong mails.
- Going back "completely" would have been easier, and would have cost 340 real orders.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
