-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which kinds of query cost the most in total?
-- Groups queries that differ only in their values. The example text can contain personal data, so share it with care.
-- Reads only. Needs: BigQuery Resource Viewer.
select
  query_info.query_hashes.normalized_literals                        as query_hash,
  count(*)                                                           as runs,
  count(distinct user_email)                                         as users,
  round(sum(total_bytes_billed) / pow(1024, 4), 2)                   as tib,
  round(avg(total_bytes_billed) / pow(1024, 3), 2)                   as gib_per_run,
  round(sum(total_slot_ms) / 3600000, 1)                             as slot_hours,
  max_by(user_email, creation_time)                                  as latest_user,
  max_by(job_id, creation_time)                                      as latest_job,
  left(max_by(query, creation_time), 200)                            as example
from `region-eu`.INFORMATION_SCHEMA.JOBS
where creation_time >= timestamp_sub(timestamp_trunc(current_timestamp(), day), interval 30 day)
  and creation_time < timestamp_trunc(current_timestamp(), day)
  and job_type = 'QUERY'
  and (statement_type is null or statement_type != 'SCRIPT')
  and not coalesce(cache_hit, false)
  and error_result is null
group by query_hash
order by tib desc, slot_hours desc
limit 25;
