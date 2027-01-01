-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: what leaves this account through shares?
-- Reads only. Needs: database role SNOWFLAKE.SECURITY_VIEWER. The view is up to 3 hours late.
select
    share_name,
    granted_on,
    privilege,
    object_database,
    object_schema,
    object_name,
    granted_by,
    created_on,
    iff(granted_on = 'TABLE', 'a table, not a view: all columns and rows leave', '') as look_at
from snowflake.account_usage.grants_to_shares
where deleted_on is null
order by share_name, granted_on, object_database, object_schema, object_name;

-- Who receives them: column "to" for the shares of kind OUTBOUND.
-- It lists only what the current role may see.
show shares;
