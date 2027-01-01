-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: what do queries wait for, in the next 60 seconds?
-- Reads only. Needs: VIEW SERVER PERFORMANCE STATE (2022 and later) or VIEW SERVER STATE (older).
-- On Azure SQL Database, replace sys.dm_os_wait_stats with sys.dm_db_wait_stats.
-- The view counts since the last start, so one look mixes weeks. This compares two moments.
set nocount on;

declare @before table (wait_type nvarchar(60) primary key, tasks bigint, wait_ms bigint, signal_ms bigint);

insert into @before (wait_type, tasks, wait_ms, signal_ms)
select wait_type, waiting_tasks_count, wait_time_ms, signal_wait_time_ms from sys.dm_os_wait_stats;

waitfor delay '00:01:00';

select top (20)
       a.wait_type,
       a.waiting_tasks_count - b.tasks                                   as waits,
       a.wait_time_ms - b.wait_ms                                        as wait_ms,
       cast(100.0 * (a.wait_time_ms - b.wait_ms)
            / nullif(sum(a.wait_time_ms - b.wait_ms) over (), 0) as decimal(5, 1)) as percent_of_list,
       cast(1.0 * (a.wait_time_ms - b.wait_ms)
            / nullif(a.waiting_tasks_count - b.tasks, 0) as decimal(18, 1)) as ms_per_wait,
       a.signal_wait_time_ms - b.signal_ms                               as waited_for_cpu_ms
from sys.dm_os_wait_stats as a
join @before as b on b.wait_type = a.wait_type
where a.wait_time_ms > b.wait_ms
  -- Background tasks that always wait. They say nothing about your queries.
  and a.wait_type not like 'SLEEP%' and a.wait_type not like 'BROKER%' and a.wait_type not like 'XE%'
  and a.wait_type not like 'QDS%' and a.wait_type not like 'HADR_FILESTREAM%' and a.wait_type not like 'SQLTRACE%'
  and a.wait_type not like 'SP_SERVER_DIAGNOSTICS%' and a.wait_type not like 'PREEMPTIVE_XE%'
  and a.wait_type not in ('LAZYWRITER_SLEEP', 'LOGMGR_QUEUE', 'CHECKPOINT_QUEUE', 'REQUEST_FOR_DEADLOCK_SEARCH',
      'DIRTY_PAGE_POLL', 'CLR_AUTO_EVENT', 'CLR_MANUAL_EVENT', 'DISPATCHER_QUEUE_SEMAPHORE', 'WAITFOR',
      'HADR_WORK_QUEUE', 'HADR_TIMER_TASK', 'HADR_LOGCAPTURE_WAIT', 'HADR_NOTIFICATION_DEQUEUE',
      'HADR_CLUSAPI_CALL', 'ONDEMAND_TASK_QUEUE', 'FT_IFTS_SCHEDULER_IDLE_WAIT', 'SOS_WORK_DISPATCHER',
      'PWAIT_EXTENSIBILITY_CLEANUP_TASK', 'PVS_PREALLOCATE', 'PARALLEL_REDO_WORKER_WAIT_WORK')
order by wait_ms desc;
