-- Copyright 2026 Cristian Arenas. Licensed under the Apache License, Version 2.0.
-- Question: which columns are marked as sensitive, but have no masking policy?
-- Reads only. Needs: database role SNOWFLAKE.GOVERNANCE_VIEWER. The views are up to 2 hours late.
-- Put the name of your own tag into the first line.
-- It cannot find columns that nobody tagged, and it does not compare data types:
-- a tag with a policy for text does not protect a number. The real proof is a test as the wrong role.
set sensitive_tag = 'PERSONAL_DATA';

with tagged as (
    select distinct
        object_database, object_schema, object_name, column_name,
        tag_database, tag_schema, tag_name, tag_value, apply_method
    from snowflake.account_usage.tag_references
    where tag_name = $sensitive_tag
      and domain = 'COLUMN'
      and object_deleted is null
),
direct_policy as (
    select distinct ref_database_name, ref_schema_name, ref_entity_name, ref_column_name
    from snowflake.account_usage.policy_references
    where policy_kind = 'MASKING_POLICY'
      and ref_column_name is not null
),
tag_policy as (
    select tag_database, tag_schema, tag_name, count(distinct policy_name) as policies
    from snowflake.account_usage.policy_references
    where policy_kind = 'MASKING_POLICY'
      and tag_name is not null
    group by 1, 2, 3
)
select
    t.object_database || '.' || t.object_schema || '.' || t.object_name   as table_name,
    t.column_name,
    t.tag_value,
    t.apply_method                                                        as how_tagged,
    iff(d.ref_column_name is not null, 'yes', 'no')                       as policy_on_column,
    coalesce(p.policies, 0)                                               as policies_on_tag,
    iff(d.ref_column_name is null and p.policies is null, 'OPEN', 'test it as the wrong role') as result
from tagged t
left join direct_policy d
  on  d.ref_database_name = t.object_database
  and d.ref_schema_name   = t.object_schema
  and d.ref_entity_name   = t.object_name
  and d.ref_column_name   = t.column_name
left join tag_policy p
  on  p.tag_database = t.tag_database
  and p.tag_schema   = t.tag_schema
  and p.tag_name     = t.tag_name
order by result, table_name, t.column_name;

-- Columns whose name sounds personal, but without that tag. Add the words of your own language.
select
    c.table_catalog || '.' || c.table_schema || '.' || c.table_name       as table_name,
    c.column_name,
    c.data_type
from snowflake.account_usage.columns c
left join snowflake.account_usage.tag_references t
  on  t.object_database = c.table_catalog
  and t.object_schema   = c.table_schema
  and t.object_name     = c.table_name
  and t.column_name     = c.column_name
  and t.tag_name        = $sensitive_tag
  and t.object_deleted is null
where c.deleted is null
  and t.tag_name is null
  and regexp_like(c.column_name, '.*(MAIL|PHONE|BIRTH|PASSPORT|IBAN|TAX_ID|SALARY|ADDRESS|LAST_?NAME).*', 'i')
order by 1, 2
limit 500;
