# When it goes wrong

## It hangs, and everything stands still

1. `pg_stat_activity`: who waits for whom? `SELECT pid, pg_blocking_pids(pid) FROM pg_stat_activity WHERE cardinality(pg_blocking_pids(pid)) > 0;`
2. Cancel the **change** (`pg_cancel_backend(pid)`), and not the customers. The queue dissolves
3. What was in front of it? A forgotten transaction, a long report
4. Again later, with `lock_timeout`

## It runs and runs

Look how far: `pg_stat_progress_create_index`, `SHOW PROCESSLIST`. Breaking off a large `ALTER` can take as long as it has already run, because it turns everything back. First calculate, then decide.

## After the release: errors

| Error | Cause | Now |
|---|---|---|
| "column does not exist" | Program before table, or old instances still run after removing | Add the column again (empty allowed) |
| "null value violates not-null" | Old program does not know the new column | Remove the must, or give a default |
| "cached plan must not change result type" | Old connections | New connections |
| Everything slow | Index is missing, statistics old | `ANALYZE`, look at the plan |
| Copy no longer runs | Form has changed there, too | See the readers |

## Back?

In phases 1 to 5: release the old program, leave the new column. Nothing lost. In phase 6 and later: the old column is missing the newest values. So, before phase 6, decide: fill it from the new one, or go forward and repair.

A `down` script that deletes a column deletes also what people have typed in meanwhile. It is often more dangerous than the fault.

## Old and new are different

Find **which** rows, and since when. Mostly: a second way that writes (admin page, import, SQL by hand) does not write both. Trigger for the time between, or find this way. Do not move the readers before it is equal.

## Deleted, and somebody needed it

Therefore: rename first, wait, then delete. And a copy of the column with its key in an own table for 90 days: costs cents.

## Half finished for two years

`address` and `addresses`, both written, nobody knows which one is right. Put the date of phase 7 on the board on the first day, with a name.

## Many services on one table

Each change needs five teams. Then the table is a public interface without an agreement. In between: views for each. Later: one owner, `architecture`.

## Migrations collide

Two branches, both number 0042. Or a migration was changed after it had run. Never change one that has run. New one on top. Check in the pipeline: from empty **and** from the state of production.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
