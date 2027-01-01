# Example: the disk fills on a Sunday

*The company and all numbers are made up. Outputs are shortened.*

## 1. The problem in one line

> Sunday 10:00. The data disk of the primary has 500 GB and is 92% full. On Friday it was 35%.

Nobody is hurt yet, but 40 GB are left. So the first question is not "why". It is "how long?"

## 2. How long do we have?

```
$ psql "service=prod" -X -f scripts/4_replication_and_wal.sql

 slot_name   | slot_type | active | wal_status | wal_kept | limit_setting
 standby_1   | physical  | t      | reserved   | 48 kB    | -1
 cdc_reports | logical   | f      | extended   | 294 GB   | -1

 archived_count | last_archived_time  | failed_count | fails_now
 812204         | 2026-11-08 09:59:41 | 3            | f

 files | wal_size | max_wal_size
 18880 | 295 GB   | 8GB
```

294 GB since Saturday 03:00 is 31 hours, so about 9.5 GB for each hour. 40 GB divided by 9.5 is **4.2 hours**. The disk is full around 14:00.

## 3. Ideas, and what the data says

| Possible cause | If true, I would see | Found |
|---|---|---|
| `max_wal_size` is too high | WAL near 8 GB | No, 295 GB. This setting is a wish, not a limit |
| The archive fails | `fails_now = t`, old last success | No, the last success is 19 seconds old. The 3 failures are from May |
| The standby is late | `standby_1` keeps much WAL | No, 48 kB |
| A slot without a reader | An inactive slot with a large `wal_kept` | **Yes:** `cdc_reports`, 294 of 295 GB |

The first idea in the chat was the archive, because "it was that in May". Ten seconds of reading ended this idea. Repairing the archive would have cost one of the four hours.

Someone else proposed to delete the oldest files in `pg_wal`. That was refused. The slot and a start after a crash may need exactly these files, and the server could stop for good.

## 4. Who owns the slot?

`cdc_reports` feeds the reporting system. Its owner answers after 20 minutes: the connector was moved to a new platform on Friday. The new one uses a slot with another name on **another** database server. The old connector was switched off on Saturday at 03:00. The slot was forgotten.

Two ways:

| Way | Effect | Cannot be undone? |
|---|---|---|
| Start the old connector again | It reads 294 GB. Nobody needs the result | Can be undone, but takes hours that we do not have |
| Drop the slot | WAL is free at the next checkpoint | Yes: the place in the stream is lost |

Because the consumer does not exist any more, losing its place costs nothing. The owner writes: "Yes, drop `cdc_reports`". That sentence goes into the incident record.

```sql
-- changes, approved by the owner at 10:31
select pg_drop_replication_slot('cdc_reports');
checkpoint;
```

## 5. The proof

| | 10:00 | 10:40 | Monday 10:00 |
|---|---|---|---|
| Size of `pg_wal` | 295 GB | 9 GB | 8 GB |
| Free on the disk | 40 GB | 326 GB | 325 GB |
| Slots | 2 | 1 | 1 |
| Standby behind | 48 kB | 56 kB | 40 kB |

286 GB went away at 10:40, and 40 plus 286 is 326. The numbers fit, so there is no second cause.

**One more look.** A logical slot also stops cleanup of old rows in the system catalog. Script 3, part A, shows no old holder now. A `VACUUM` of `pg_attribute` ran by itself at 10:52.

## 6. So that it does not come back

The limit is calculated, not guessed:

```
free at the normal peak (65% of 500)  325 GB
minus normal WAL and the bulk load    -35 GB
minus 20% of the disk as reserve     -100 GB
                                     = 190 GB
190 GB / 9.5 GB per hour             = 20 hours
```

- `max_slot_wal_keep_size = 190GB`, after a yes from the owner. A dead consumer now has 20 hours, and then loses its place instead of the primary losing its disk.
- 20 hours are shorter than a weekend. So there is also an alert when a slot is inactive for 30 minutes, and it goes to the person on call.
- The checklist for switching off a connector has a new line: "drop the slot, and show the empty list".

## The report

> **Cause:** the replication slot `cdc_reports` had no reader since Saturday 03:00 and kept 294 GB of WAL.
> **Proof:** slot inactive, 294 of 295 GB. After dropping it, 286 GB were free within ten minutes.
> **Effect:** none for users. The disk would have been full at about 14:00.
> **Changed:** slot dropped at 10:31, limit of 190 GB set at 11:15. Old value: -1.
> **Not checked:** the other three database servers. They have the same default, without a limit.

## What to notice

- The remaining time was calculated first. It decided how careful we could be.
- "No limit" is a default. Nobody had decided it.
- The dangerous command was the right one, but only after the owner said that the consumer was gone.
- The last line of the report is the next task.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
