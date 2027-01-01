-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which grants are wide: for everybody, for single people, or with very strong rights?
-- Reads only. The information schema shows only what you may see. With MANAGE alone you see only your own grants,
-- so run it as a metastore admin or owner. Grants that come from ABAC GRANT policies are not in this list.
with grants as (
    select 'CATALOG' as level, catalog_name as object_name, grantee, privilege_type, inherited_from
    from system.information_schema.catalog_privileges
    union all
    select 'SCHEMA', concat_ws('.', catalog_name, schema_name), grantee, privilege_type, inherited_from
    from system.information_schema.schema_privileges
    union all
    select 'TABLE', concat_ws('.', table_catalog, table_schema, table_name), grantee, privilege_type, inherited_from
    from system.information_schema.table_privileges
)
select
    level,
    object_name,
    grantee,
    privilege_type,
    case
        when grantee in ('account users', 'users') and replace(privilege_type, '_', ' ') <> 'BROWSE'
            then 'everybody has this right'
        when replace(privilege_type, '_', ' ') in ('ALL PRIVILEGES', 'MANAGE', 'EXTERNAL USE SCHEMA')
            then 'very strong right: is it a small group, and is it needed?'
        when grantee like '%@%'
            then 'a single person: use a group'
    end as reason
from grants
where (inherited_from is null or inherited_from = 'NONE')
  and (   (grantee in ('account users', 'users') and replace(privilege_type, '_', ' ') <> 'BROWSE')
       or replace(privilege_type, '_', ' ') in ('ALL PRIVILEGES', 'MANAGE', 'EXTERNAL USE SCHEMA')
       or grantee like '%@%')
order by case level when 'CATALOG' then 1 when 'SCHEMA' then 2 else 3 end, object_name, grantee;
