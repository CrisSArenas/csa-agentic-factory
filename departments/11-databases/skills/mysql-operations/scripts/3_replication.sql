-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: does the replica really follow, and what stopped it?
-- Reads only. Run it on the replica. MySQL 8.4 and 9.7.

-- A. The receiver: does it get the changes?
select channel_name, service_state, received_transaction_set, last_error_number, last_error_message,
       last_error_timestamp, last_heartbeat_timestamp
from performance_schema.replication_connection_status;

-- B. The workers: what do they apply now, and how long ago was it committed on the source?
select channel_name, worker_id, service_state, applying_transaction,
       case when applying_transaction <> ''
            then timestampdiff(second, applying_transaction_original_commit_timestamp, now(6)) end as seconds_behind,
       last_applied_transaction, last_error_number, last_error_message, last_error_timestamp
from performance_schema.replication_applier_status_by_worker
order by channel_name, worker_id;

-- C. Changes that exist here and not on the source show up as an extra server UUID in this set.
-- Compare it with the same query on the source.
select @@server_uuid as this_server, @@gtid_executed as executed, @@gtid_purged as purged;

select @@replica_parallel_workers as workers, @@replica_preserve_commit_order as keeps_order,
       @@read_only as read_only, @@super_read_only as super_read_only, @@relay_log_recovery as relay_log_recovery;
