# Once, twice, never

| Promise | Means | Danger |
|---|---|---|
| At most once | Mark first, then work | Loss |
| At least once | Work first, then mark | Double. **The normal case** |
| Exactly once | Within one system, with transactions (Kafka to Kafka, Flink with matching sinks) | Ends where a mail, a payment, another database begins |

So: at least once, plus a target that does not mind repeats.

## Four ways to not mind

**1. Unique number in the target**

```sql
INSERT INTO payments_seen (event_id, order_id, amount_cents) VALUES (:id, :order, :amount)
ON CONFLICT (event_id) DO NOTHING;
```

**2. Event and effect in one transaction**

```sql
BEGIN;
INSERT INTO processed_events (event_id) VALUES (:id) ON CONFLICT DO NOTHING;
-- 0 rows inserted? Then already done: ROLLBACK, go on
UPDATE accounts SET balance_cents = balance_cents + :amount WHERE account_id = :account;
COMMIT;
```

**3. State instead of plus.** "Position is X at 10:15:00", only if it is newer:

```sql
UPDATE vans SET lat = :lat, lon = :lon, seen_at = :t WHERE van_id = :v AND seen_at < :t;
```

That also solves the wrong order.

**4. Pass the key on.** To payment services with their key against doubles, built from `event_id`.

How long do you keep the numbers? Longer than the longest possible replay.

## Database and event together

The order is saved, then the event is sent, and in between it dies. Order without an event. The other way round: event without an order. Two systems, no common transaction.

**Outbox:**

```sql
BEGIN;
INSERT INTO orders (...) VALUES (...);
INSERT INTO outbox (event_id, type, payload) VALUES (...);
COMMIT;
```

A small job, or change data capture, reads `outbox` in order, and sends. Can send twice (see above), and never loses anything.

## Change data capture

Reads the log of the database: also deletions, without load by queries. But: it shows **rows**, and not meaning ("status 3 -> 4"). Use the outbox for what others shall understand. At the beginning a complete picture, then the changes: both must fit together without a gap. And the log grows if the reader stands still: PostgreSQL keeps it **until the disk is full**. Alarm.

## Where do doubles come from?

Sender did not get an answer, and sends again. Consumer was too slow, its part was given to another. Replay. Two senders. The source itself: button pressed twice. Against the last one, `event_id` does not help: these are two events. That needs a rule of the business.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
