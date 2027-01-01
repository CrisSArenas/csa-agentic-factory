-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: would a failover lose data, and how long would it take?
-- Reads only. Run it on the primary. Needs: VIEW SERVER PERFORMANCE STATE (2022 and later) or VIEW SERVER STATE.
select g.name as ag_name, r.replica_server_name, s.role_desc, r.availability_mode_desc, r.failover_mode_desc,
       s.connected_state_desc, s.synchronization_health_desc, db_name(d.database_id) as database_name,
       d.synchronization_state_desc, d.is_suspended, d.suspend_reason_desc,
       d.log_send_queue_size / 1024                                       as not_sent_mb,
       d.redo_queue_size / 1024                                           as not_redone_mb,
       cast(1.0 * d.redo_queue_size / nullif(d.redo_rate, 0) as decimal(18, 0)) as redo_seconds_left,
       d.secondary_lag_seconds, d.last_commit_time
from sys.availability_groups as g
join sys.availability_replicas as r on r.group_id = g.group_id
join sys.dm_hadr_availability_replica_states as s on s.replica_id = r.replica_id
left join sys.dm_hadr_database_replica_states as d on d.replica_id = r.replica_id and d.group_id = r.group_id
order by g.name, r.replica_server_name, database_name;
-- not_sent_mb is what you can lose in a forced failover.
-- Only SYNCHRONIZED on a synchronous replica means: no loss.
