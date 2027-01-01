-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: what can every user of the account use, because it was granted to PUBLIC?
-- Reads only. Needs: database role SNOWFLAKE.SECURITY_VIEWER.
-- Some lines about the SNOWFLAKE database are there by default, for example for AI features.
-- Remove those too, if not everyone may use them.
select
    granted_on,
    privilege,
    table_catalog            as database_name,
    table_schema             as schema_name,
    count(*)                 as objects,
    min(name)                as example,
    listagg(distinct granted_by, ', ') as granted_by,
    max(created_on)          as last_granted
from snowflake.account_usage.grants_to_roles
where grantee_name = 'PUBLIC'
  and granted_to = 'ROLE'
  and deleted_on is null
group by 1, 2, 3, 4
order by iff(privilege in ('OWNERSHIP', 'INSERT', 'UPDATE', 'DELETE', 'TRUNCATE'), 0, 1), objects desc;
