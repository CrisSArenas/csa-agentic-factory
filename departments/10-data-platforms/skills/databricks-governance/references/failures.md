# Access problems: sign, cause, proof, repair

Everything here only reads, unless it says **changes**.

## Someone sees too little

### "I have SELECT, and I still get `INSUFFICIENT_PERMISSIONS`" or "the table does not exist"

Check in this order, and stop at the first "no":

```
1. Is the catalog open for this workspace?      binding of the catalog
2. USE CATALOG for this user or a group?        SHOW GRANTS `user` ON CATALOG cat
3. USE SCHEMA?                                  SHOW GRANTS `user` ON SCHEMA cat.sch
4. SELECT on the table, schema or catalog?      SHOW GRANTS `user` ON TABLE cat.sch.tab
5. Is the user in the group?                    account group, not a workspace-local one
6. Does the compute support Unity Catalog?      standard or dedicated access mode
```

Number 2 or 3 is missing in most cases. Number 5 is the one that costs hours: groups made in a workspace do not count in Unity Catalog.

### It works for me, but not in the job

The job runs as another identity. Ask with the name of the service principal (its application id), and not with yours.

### A table is suddenly empty for everybody

- **Causes:** a row filter that returns false for an empty value. A filter that compares a group name after the group was renamed. A very old runtime, which gets no rows from a protected table instead of an error.
- **Prove:** `SHOW EFFECTIVE POLICIES ON TABLE cat.sch.tab`, then ask with an exempt identity. If that one sees rows, it is the filter.

### All queries in a catalog fail since this morning

| Message | Cause | Repair (**changes**) |
|---|---|---|
| `UC_ABAC_UNKNOWN_TAG_POLICY` | Somebody deleted a governed tag that a policy uses. It hits **all** tables under the policy, also those without the tag | Create the tag again, or change the policy |
| `UC_DEPENDENCY_DOES_NOT_EXIST` | The function of a policy was deleted | Bring the function back |
| An error about several filters or masks | Two different rules apply to the same user and table | Change `TO` and `EXCEPT` so that only one applies, or use the same function in both |

This is by design: when a rule cannot be checked, access is refused. Do not "repair" it by removing the policy.

## Someone sees too much

### A user sees the real value although a mask exists

| Look at | Possible reason |
|---|---|
| Tag on the **column** | Only the table has it. Columns do not inherit |
| `TO` and `EXCEPT` | The user is in an exempt group, often through another group |
| Another table | A copy, an extract or a view, made by an identity that was exempt |
| A search index or an export | It was built from the real data, and has its own access rules |
| The result of a dashboard | It can be shown with the rights of the person who published it. Check the sharing settings |

**Repair the copy as well.** And say in the report since when the copy existed and who read it, see script 3. This can be a data incident: then use `security-incident`.

### Everyone can read a schema

- **Cause:** a grant to `account users` high up, or the default workspace catalog: all users of the workspace get `USE CATALOG` on it, and may create tables in its `default` schema. So private work lands in a shared place.
- **Prove:** script 2.
- **Repair (changes):** give the right to the real groups first, wait a week, look who would lose access, and then revoke.

### A former employee still owns tables

- **Effect:** nobody else may be able to change rights, and jobs that run as this person can stop.
- **Repair (changes):** the owner of the schema or catalog, or a metastore admin, moves the ownership to a group. For views, functions and models, only a metastore admin can give them to any identity. For tables from a pipeline, change the run-as identity of the **pipeline**.

## Masks and pipelines

### Silver or gold contains `***` for good

- **Cause:** the identity of the pipeline is under the policy. So it read the masked value, and stored it. Streaming tables and materialized views keep what the pipeline saw.
- **Prove:** count different values: `SELECT count(DISTINCT email) FROM ...`. One single value in a large table says it all.
- **Repair (changes):** add the service principal to `EXCEPT`, and load the table again. Check first that the source still has the data.
- **Important:** now the target has real values. It needs the tag too, **before** you load.

### `MERGE` or a clone fails on a protected table

Clones work only for an identity that is exempt from every policy on the table. `MERGE` does not accept rules with nesting, totals, windows or random functions. Make the function simpler, or exempt the writing identity.

## Lineage and audit

### Lineage shows no reader, but somebody complains after the drop

Lineage is a **subset** of what really happens. It misses, among others: objects that were renamed, access by path, some functions, and RDD code. For runs sent by `runs/submit`, the table is there, but the link to the job is not.

Before you drop: lineage, **and** the audit log, **and** a closed door. Take the rights away for two weeks, and keep the table. A wrong `REVOKE` is repaired in a minute. Managed tables can also be brought back with `UNDROP`, by default for 7 days.

### The audit query is slow or empty

- Filter on `event_date`. Without it, you read everything.
- Events of the account have `workspace_id = 0`.
- Most events are kept in the **region** of the workspace. Ask there.
- Some definitions, such as view text, are hidden unless you are an account admin or in the group `databricks_pii_access`.

## Checked

Checked on 2026-12-31 in the official docs: [privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/), [list of privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/privileges), [how rights work](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts), [admin roles](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/admin-privileges), [best practices](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices), [policies](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/policies), [how policies are evaluated](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/policy-evaluation), [limits of policies](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/requirements), [policy or table filter](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/abac-vs-rls-cm), [filters and masks](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/), [governed tags](https://docs.databricks.com/aws/en/admin/governed-tags/), [binding](https://docs.databricks.com/aws/en/catalogs/binding), [lineage](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-lineage), [audit table](https://docs.databricks.com/aws/en/admin/system-tables/audit-logs).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
