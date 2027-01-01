-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: are the standbys close, and does anything keep old WAL on the disk?
-- Reads only. Needs: pg_monitor. Run it on the primary.

-- A. Standbys and logical subscribers, in bytes behind the primary.
select application_name, client_addr, state, sync_state,
       pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), sent_lsn))    as not_sent,
       pg_size_pretty(pg_wal_lsn_diff(sent_lsn, flush_lsn))               as not_flushed,
       pg_size_pretty(pg_wal_lsn_diff(flush_lsn, replay_lsn))             as not_replayed,
       replay_lag
from pg_stat_replication
order by application_name;

-- B. Slots. An inactive slot without a limit fills the disk.
select slot_name, slot_type, database, active, wal_status,
       pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) as wal_kept,
       pg_size_pretty(safe_wal_size)                                      as room_until_lost,
       current_setting('max_slot_wal_keep_size')                          as limit_setting
from pg_replication_slots
order by pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn) desc nulls last;

-- C. The archive. Failures newer than the last success mean: no point-in-time recovery since then.
select archived_count, last_archived_wal, last_archived_time,
       failed_count, last_failed_wal, last_failed_time,
       coalesce(last_failed_time > last_archived_time, last_failed_time is not null) as fails_now
from pg_stat_archiver;

-- D. Size of the WAL folder. pg_ls_waldir is open to pg_monitor.
select count(*) as files, pg_size_pretty(sum(size)) as wal_size,
       current_setting('max_wal_size') as max_wal_size, current_setting('wal_keep_size') as wal_keep_size
from pg_ls_waldir();
