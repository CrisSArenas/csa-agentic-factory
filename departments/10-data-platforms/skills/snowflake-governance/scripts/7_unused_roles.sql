-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which account roles did nobody use as the primary role for 90 days?
-- Reads only. Needs: SNOWFLAKE.SECURITY_VIEWER for roles and grants, and a role that may read QUERY_HISTORY.
-- A role can be needed although it is listed: it is part of another role, used as a secondary role,
-- or belongs to a job that runs once a year. Ask before you remove anything.
with used as (
    select role_name, max(start_time) as last_query
    from snowflake.account_usage.query_history
    where start_time >= dateadd(day, -90, current_timestamp())
    group by role_name
),
people as (
    select role, count(*) as users
    from snowflake.account_usage.grants_to_users
    where deleted_on is null
    group by role
),
inside as (
    select name as role_name, count(*) as part_of_roles
    from snowflake.account_usage.grants_to_roles
    where granted_on = 'ROLE' and privilege = 'USAGE' and deleted_on is null
    group by name
),
owns as (
    select grantee_name as role_name, count(*) as owned_objects
    from snowflake.account_usage.grants_to_roles
    where privilege = 'OWNERSHIP' and granted_to = 'ROLE' and deleted_on is null
    group by grantee_name
)
select
    r.name                          as role_name,
    r.created_on,
    coalesce(p.users, 0)            as users,
    coalesce(i.part_of_roles, 0)    as part_of_roles,
    coalesce(o.owned_objects, 0)    as owned_objects,
    r.comment
from snowflake.account_usage.roles r
left join used   u on u.role_name = r.name
left join people p on p.role      = r.name
left join inside i on i.role_name = r.name
left join owns   o on o.role_name = r.name
where r.deleted_on is null
  and r.role_type = 'ROLE'
  and u.role_name is null
order by part_of_roles, users desc, role_name;
