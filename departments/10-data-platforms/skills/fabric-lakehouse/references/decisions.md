# Decisions on Microsoft Fabric

Fabric changes every month. Names and limits were read on the date at the end. Look again before you promise something.

## Which store?

| | Lakehouse | Warehouse | Eventhouse | SQL database |
|---|---|---|---|---|
| Written with | Spark, pipelines, dataflows | T-SQL, pipelines, dataflows | Streams, KQL | An application |
| Read with | Spark, T-SQL (read-only), Power BI | T-SQL, Spark, Power BI | KQL, T-SQL, Power BI | T-SQL |
| Changes in several tables at once | No | Yes | No | Yes |
| Files without structure | Yes | No | Text and JSON | No |
| Who cares for file sizes | **You** | The service | The service | The service |
| Watch out | No care means slow reading after weeks | No recursive queries, triggers or materialized views. Conflicts are counted for the whole table, not for the row | Data in OneLake is opt-in. While it is on, you cannot rename tables or delete rows | Not made for large reports |

**When both fit:** let the people who repair it at night decide. Someone who knows only T-SQL cannot repair a notebook.

## Copy, mirror or shortcut?

| Situation | Choose | Price |
|---|---|---|
| The data is already in OneLake, or in a cloud storage as Delta | Shortcut | The target must stay where it is. Rename it, and the shortcut breaks |
| A database that applications use | Database mirroring | You get the tables as they are. You still have to clean them |
| A catalog of another platform, such as Databricks Unity Catalog | Metadata mirroring. It uses shortcuts inside | Care for the files stays at the source |
| You must change the data on the way | Pipeline, dataflow or notebook | Compute, and your own care |
| Storage in another cloud, read often | Shortcut with the cache on | Files above 1 GB are not cached |

**Whose eyes does the shortcut use?**

| Kind | Reads the target as | So |
|---|---|---|
| OneLake to OneLake, default | The person who asks | They need rights on **both** sides |
| OneLake to OneLake, delegated | One fixed identity | Rights are managed at the shortcut. To change the kind, delete it and create it again |
| To another cloud, tenant or system | Always one fixed identity | Everybody sees what this identity may see, until you set OneLake roles on it |
| Through Direct Lake on SQL, or a SQL endpoint in delegated mode | The **owner** of the item | The rights of the real user at the target are not checked |

A capacity that reads through a shortcut pays for the reading. The one that stores pays for the storage. So a producer can even pause its capacity.

## Which Direct Lake?

| | On OneLake | On SQL endpoint | Import |
|---|---|---|---|
| Use it for | New models | Models that must follow SQL rules or views, and may be slower | Small data, changes made in Power Query, no Fabric capacity |
| Above the limits | Refresh **fails** | Falls back to slow queries, and says nothing | No such limits |
| SQL rules for rows | **Ignored** | Work, but each such query is slow | Must be built again in the model |
| Several sources in one model | Yes | No | Yes |
| Fresh data | Seconds after the load, by itself | The same | After a full refresh |

In development set `DirectLakeBehavior` to `DirectLakeOnly` for models on SQL. Then a fallback becomes an error that you can see.

## Where does security live?

| | OneLake roles, endpoint in user mode | SQL rules, endpoint in delegated mode (default) |
|---|---|---|
| Works for | Spark, SQL and Direct Lake on OneLake | **Only** requests through the SQL endpoint |
| Rows, columns | In the role | `CREATE SECURITY POLICY`, `GRANT` with columns |
| Masking | Not supported | Yes |
| Choose it when | Several engines read the same table | Readers only use SQL, and have no other way in |

Rules that surprise people:

1. Roles only **give** access. There is no "deny". Two roles are added together.
2. Keep row and column rules that belong together in one role. Across two roles this is not supported.
3. New items have a role `DefaultReader`. As long as it exists, everybody with `ReadAll` sees everything.
4. A Viewer reads through SQL, but not through Spark or OneLake, until a role or `ReadAll` is given.

## How many workspaces?

| Situation | Cut |
|---|---|
| One small team, one subject | Three: development, test, production |
| Raw and cleaned data belong to one team, reports to others | Split the report layer, in each stage |
| Many teams | One set for each team, connected by shortcuts |
| One heavy job disturbs all others | Another workspace on another **capacity**. A workspace alone does not separate compute |

## Checked

Checked on 2026-12-31: [choose a store](https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-data-store), [lakehouse or warehouse](https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-lakehouse-warehouse), [T-SQL in the warehouse](https://learn.microsoft.com/en-us/fabric/data-warehouse/tsql-surface-area), [transactions](https://learn.microsoft.com/en-us/fabric/data-warehouse/transactions), [eventhouse in OneLake](https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-house-onelake-availability), [shortcuts](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts), [shortcut security](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcut-security), [mirroring](https://learn.microsoft.com/en-us/fabric/mirroring/overview), [Direct Lake](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-overview), [fallback](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-how-it-works), [OneLake roles](https://learn.microsoft.com/en-us/fabric/onelake/security/data-access-control-model), [access modes](https://learn.microsoft.com/en-us/fabric/onelake/security/sql-analytics-endpoint-onelake-security), [workspace roles](https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces), [table care](https://learn.microsoft.com/en-us/fabric/fundamentals/table-maintenance-optimization), [lakehouse in git](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-git-deployment-pipelines).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
