-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: who can become an administrator, directly or through other roles?
-- Reads only. Needs: database role SNOWFLAKE.SECURITY_VIEWER. The views are up to 2 hours late.
-- SECURITYADMIN is included, because it can grant any right to anybody.
with recursive role_grants as (
    select name as inner_role, grantee_name as outer_role
    from snowflake.account_usage.grants_to_roles
    where granted_on = 'ROLE'
      and granted_to = 'ROLE'
      and privilege = 'USAGE'
      and deleted_on is null
),
reach as (
    select
        column1::varchar(16777216) as admin_role,
        column1::varchar(16777216) as role_name,
        column1::varchar(16777216) as path,
        0                          as steps
    from values ('ACCOUNTADMIN'), ('SECURITYADMIN')
    union all
    select r.admin_role, g.outer_role, g.outer_role || ' > ' || r.path, r.steps + 1
    from reach r
    join role_grants g on g.inner_role = r.role_name
    where r.steps < 10
      and g.outer_role <> 'ACCOUNTADMIN'   -- its way to SECURITYADMIN is normal and listed above
)
select
    r.admin_role,
    u.grantee_name                          as user_name,
    r.path                                  as way,
    r.steps                                 as roles_between,
    x.type                                  as user_type,
    x.has_mfa,
    x.default_role,
    x.last_success_login
from reach r
join snowflake.account_usage.grants_to_users u
  on u.role = r.role_name and u.deleted_on is null
join snowflake.account_usage.users x
  on x.name = u.grantee_name and x.deleted_on is null
order by r.admin_role, roles_between desc, user_name;
