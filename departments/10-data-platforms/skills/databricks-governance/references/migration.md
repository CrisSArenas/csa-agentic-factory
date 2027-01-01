# From the Hive metastore to Unity Catalog

The copy of the tables is the easy part. Most of the time goes into groups, paths in code, and jobs that nobody owns.

## 1. Count before you plan

| Question | Why it decides the plan |
|---|---|
| How many tables were read in the last 90 days? | Often a large part is dead. Dead tables are archived and not moved |
| Which format? | Delta is simple. Parquet, CSV and Hive formats need their own step |
| Where are the files: in the DBFS root, in a mount, or in your own storage? | This decides the method, see below |
| Which jobs use `/mnt/`, `dbfs:/` or `hive_metastore.` in code? | This is the real work |
| Which runtimes? | Old ones must be raised before, and not at the same time |

UCX is a tool from Databricks Labs that makes this list and can also move groups and tables. It is good, but it comes **without official support**. Plan for that.

## 2. Choose the method for each group of tables

| Table | Method | Keeps history? | Know this |
|---|---|---|---|
| Many tables, long move, old and new side by side | **Federate** the metastore as a foreign catalog, then convert table by table | Yes, when you convert | Databricks recommends this way. Rights work from the first day |
| Foreign Delta table, outside the DBFS root | `ALTER TABLE ... SET MANAGED MOVE` or `COPY` | Yes | Needs runtime 17.3 or higher, and the old table must be an **external** Hive table. `MOVE` switches off the access by the old catalog, `COPY` keeps it |
| External table, should stay where it is | `SYNC` | The files stay, so yes | Can be repeated, until you switch over. It also writes a note into the properties of the old table |
| Managed table in the **DBFS root**, Delta | `CREATE TABLE ... DEEP CLONE` | **No** | `SYNC` cannot do it. Old versions are lost for time travel. Keep the old table as long as you need them |
| Not Delta | `CREATE TABLE AS SELECT`, or convert to Delta first | No | Compare types and empty values after the copy |
| External table already in Unity Catalog | `ALTER TABLE ... SET MANAGED`, without `MOVE` or `COPY` | Yes | Can be rolled back for 14 days |

Write down for each table: method, old name, new name, owner, test, and day of the switch.

## 3. The order

1. **Groups.** Move them from the workspace to the account, from the company directory. Without this, all grants later are wrong.
2. **Storage.** One credential and a few external locations, made by a small group. Nobody gets file rights on them for daily work.
3. **Catalogs and schemas,** with owners and grants. Empty, but already tested.
4. **One small domain from end to end:** tables, jobs, dashboards, rights. Learn from it, then plan the rest.
5. **The other domains,** the ones with the most readers last.
6. **Files.** From mounts and DBFS into volumes.
7. **Close the old way:** no rights on `hive_metastore`, then switch off direct access for the workspace.

## 4. Switch one domain over

1. Freeze changes to the tables of this domain.
2. Copy or convert. Compare counts, sums and the newest time.
3. Put the new names into the code. Pass the catalog as a parameter, and do not replace one fixed name by another.
4. Run old and new side by side for a few days, and compare the results.
5. Give readers the new names. Write a comment on the old table that names the new one. In the form `This table is deprecated. Please use cat.sch.tab instead of hive_metastore.sch.tab.`, the editors show a warning.
6. Take away the rights on the old table. **Wait.** What breaks now was not on your list.
7. Only then, and with a yes from the owner: delete.

## Traps

| Trap | What happens | Better |
|---|---|---|
| Dropping a schema in a **federated** catalog | `DROP` also runs in the old metastore, and there is no `UNDROP` there | Treat the foreign catalog as the real thing. Allow reading only |
| The same files registered in two places | Changes in one are not seen in the other | One place writes. The other only reads, for a short time |
| A new table gets old rights | Old table ACLs are not the same as new grants | Give new grants from the plan, and do not copy the old mess |
| Partition commands of Hive | They do not work on Unity Catalog tables | Remove `MSCK REPAIR` and similar lines from jobs |
| Everything on one weekend | One error stops all teams | Domain by domain, each with its own way back |
| "We clean up later" | Two worlds for years, and the old one has no protection | A date for closing, in the plan, with a name |

## Done when

- No job has read `hive_metastore` for 30 days, seen in the logs and not in a survey
- Every moved table has an owner group and a tested refusal
- Direct access to the old metastore is off, and a test shows the error
- The old storage has a date for deletion, and a name

## Checked

Checked on 2026-12-31: [upgrade overview](https://docs.databricks.com/aws/en/data-governance/unity-catalog/upgrade), [tables and views](https://docs.databricks.com/aws/en/data-governance/unity-catalog/migrate), [federation](https://docs.databricks.com/aws/en/data-governance/unity-catalog/hms-federation/), [convert to managed](https://docs.databricks.com/aws/en/tables/convert-external-managed), [UCX](https://docs.databricks.com/aws/en/data-governance/unity-catalog/ucx), [switch off the old metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/disable-hms).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
