-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: who waits for a lock, and who is at the start of the line?
-- Reads only. Needs: pg_monitor. Run it a few times. One picture proves little.
with waiting as (
    select pid, unnest(pg_blocking_pids(pid)) as blocked_by
    from pg_stat_activity
    where cardinality(pg_blocking_pids(pid)) > 0
)
select w.pid                              as waiting_pid,
       now() - a.query_start              as query_runs_for,
       a.wait_event_type,
       a.wait_event,
       left(a.query, 80)                  as waiting_query,
       w.blocked_by                       as blocker_pid,
       b.state                            as blocker_state,
       now() - b.xact_start               as blocker_transaction_age,
       b.usename                          as blocker_user,
       b.application_name                 as blocker_app,
       left(b.query, 80)                  as blocker_last_query,
       not exists (select 1 from waiting as x where x.pid = w.blocked_by) as blocker_is_root
from waiting as w
join pg_stat_activity as a on a.pid = w.pid
left join pg_stat_activity as b on b.pid = w.blocked_by
order by blocker_is_root desc, blocker_transaction_age desc nulls last;
-- blocker_pid 0 means a prepared transaction. Look in pg_prepared_xacts.
-- blocker_last_query is the last one of that session. It may not be the one that took the lock.

-- Table locks that somebody waits for.
select l.relation::regclass as table_name, l.mode, l.granted, l.pid, now() - l.waitstart as waits_for
from pg_locks as l
where l.relation in (select relation from pg_locks where not granted and relation is not null)
  and l.database = (select oid from pg_database where datname = current_database())
order by l.relation, l.granted desc, l.waitstart;
