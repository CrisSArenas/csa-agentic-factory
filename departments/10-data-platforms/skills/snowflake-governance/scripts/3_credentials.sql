-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which keys and tokens exist, and which are old, unused or without an end?
-- Reads only. Shows names and dates, never a secret. Needs: database role SNOWFLAKE.SECURITY_VIEWER.
select
    c.user_name,
    u.type                                        as user_type,
    c.type                                        as credential_type,
    c.name                                        as credential_name,
    c.status,
    c.created_on,
    c.last_used_on,
    c.expiration_date,
    c.created_by,
    c.additional_details:ROLE_RESTRICTION         as limited_to_roles,
    case
        when u.disabled::string = 'true'                                      then 'user is disabled'
        when c.status = 'EXPIRED'                                             then 'ended: remove it'
        when c.last_used_on is null
             and c.created_on < dateadd(day, -30, current_timestamp())        then 'never used'
        when c.last_used_on < dateadd(day, -90, current_timestamp())          then 'not used for 90 days'
        when c.created_on < dateadd(day, -365, current_timestamp())           then 'older than one year: rotate'
        when c.expiration_date is null and c.type in ('PAT', 'KEYPAIR')       then 'has no end'
        else ''
    end                                           as look_at
from snowflake.account_usage.credentials c
left join snowflake.account_usage.users u
  on u.name = c.user_name and u.deleted_on is null
where c.domain <> 'MFA_METHOD'
order by iff(look_at = '', 1, 0), c.user_name, c.created_on;
