-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which schemas and tables belong to a person and not to a group?
-- Reads only. It shows only objects that you may see yourself. For the full picture, run it as a metastore admin.
-- A person is recognized by the @ in the name. Service principals appear as an application id.
select
    'TABLE'                                                    as object_type,
    table_catalog                                              as catalog_name,
    table_schema                                               as schema_name,
    table_owner                                                as owner,
    count(*)                                                   as objects,
    max(last_altered)                                          as last_change,
    min(table_name)                                            as one_example
from system.information_schema.tables
where table_owner like '%@%'
  and table_schema <> 'information_schema'
group by table_catalog, table_schema, table_owner

union all

select
    'SCHEMA',
    catalog_name,
    schema_name,
    schema_owner,
    1,
    last_altered,
    schema_name
from system.information_schema.schemata
where schema_owner like '%@%'
  and schema_name <> 'information_schema'

order by object_type, objects desc;
