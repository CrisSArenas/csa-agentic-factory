# When calculating the past goes wrong

| Sign | Cause | Do |
|---|---|---|
| The app is slow since it runs | Portions too large, no pause, same machine | Stop. Smaller, by key, with pauses |
| Table has become twice as large | Old versions of rows wait for tidying | Smaller portions, give `VACUUM` time |
| Broken off, nobody knows where | No record | Count by day, then make the record, from there on |
| Twice in it | Appended instead of replaced | Delete the piece, again |
| Values are slightly different | Second script, or today's rules for then | Same code, rules with a date |
| Yesterday is missing now | Daily run and backfill at the same place | Let it end earlier, daily run again |
| Customers get mails | Trigger, queue, webhook | Stop at once. Who got what? Say sorry. See below |
| Others are 3 hours behind | Change data capture sends each row | Tell them before, portions, or around it |
| Costs are ten times as high | Each portion reads the complete table | Filter on the partition, estimate before |
| Result is the same as before | Cache, view points to the old one, filter does not hit | Look at a row that must change |

## Something was sent out

1. Stop the sending, and not only the job
2. Who received what, when? List
3. Which effects: payments, orders, deletions?
4. Tell support, before the telephone rings
5. Honest message: "You received a mail today about an order of last year. That was our mistake, nothing was charged."

Beforehand: search for everything that listens. `SELECT * FROM information_schema.triggers`, consumers of the topic, jobs that look at `updated_at`. The last one is the sneaky one: you change a column, `updated_at` becomes today, and another system believes that 4 million orders are new. Set it on purpose, or keep the old one.

## The raw data of back then are gone

Then you can repair only what can be derived. Say which days remain as they are, and mark them (`quality = 'estimated'`). Do not invent anything. And from today on: keep the raw layer.

## It takes three weeks

Is all of it needed? Last 13 months first, then look if anybody asks for more. Can it be filled only when it is read? Can it be replaced by a rule in a view?

## Wrong after the end

Therefore the copy. Exchange back in one step, tell them, search in peace. Without a copy: calculate it once more, with the right rule. Possible only if the inputs were not changed.

## Done for the third time

The same hole each quarter. Then it is no backfill, it is a fault in the daily run. Look at late arrivals in `build-pipeline`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
