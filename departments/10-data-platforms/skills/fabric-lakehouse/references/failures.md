# Fabric failures: sign, cause, proof, repair

These checks only read, unless it says **changes**.

## A. It is refused or slow

| Sign | Cause | Proof | Repair |
|---|---|---|---|
| `CapacityLimitExceeded`, or "Your organization's Fabric compute capacity has exceeded its limits" | Throttling, third or fourth stage | Throttling chart and system events in the metrics app | [Capacity](capacity.md), "Stop it now" |
| Each click takes 20 seconds longer, for everybody | Throttling, second stage | The same. The delay is always about the same | The same |
| One report is slow, all others are fast | Not the capacity. The model or its tables | Other items on the same capacity at the same time | Part B |
| `HTTP 430 TooManyRequestsForCapacity` in a notebook | All Spark cores are in use | Monitoring hub: what runs now? | Stop idle sessions, smaller pools, or let a schedule start it, because scheduled jobs wait in a queue |
| "This query was rejected due to current capacity constraints" | One warehouse query is too large for this size | It fails also when nothing else runs | Read less, or a larger size |
| It was fast on Friday, and is refused on Monday | A weekend job or backfill. Its cost lasts 24 hours | Background part of the chart, sorted by item | Run backfills elsewhere |

## B. Direct Lake

### The refresh fails after weeks without a change

- **Cause:** the table has more files, row groups or rows than the capacity allows. Small loads add small files every day. On OneLake this stops the model. On the SQL endpoint it only gets slow.
- **Prove:** count the files: `DESCRIBE DETAIL` in Spark, column `numFiles`. Compare with the table in [capacity](capacity.md).
- **Repair (changes):** `OPTIMIZE`, then automatic compaction for the next loads. A larger capacity is the last answer.

### The report is slow since somebody added row rules

- **Cause:** a model on the SQL endpoint found rules for rows or masking, and falls back to queries against the endpoint. By default it says nothing.
- **Prove:** run `EVALUATE TABLETRAITS()` as a DAX query. The column `[DirectLakeFallbackInfo]` names the reason for each table.
- **Repair:** move the rules to the model or to OneLake roles. Do not remove them because of the speed.

### The report shows yesterday's data

| Possible cause | If true, I would see |
|---|---|
| Automatic update is off, or stopped after an error | The refresh history of the model shows an error. A manual refresh works |
| The load has not finished | The table history has no new version |
| The SQL endpoint is behind | Spark has the rows, and the endpoint does not. See part C |

### One table cannot be used in the model

Types such as binary, GUID or nested ones are not supported. Both sides of a relation need the same type, and the "one" side must be unique. A duplicate key lets queries fail, not the refresh.

## C. The SQL endpoint shows something else than Spark

| Sign | Cause | Repair |
|---|---|---|
| A new table is missing | The sync has not run. It sleeps after 15 minutes without queries | Start the sync in the portal or by the API, as the last step of the load |
| It is missing for hours | Not a Delta table, not in `Tables`, or an external table made in Spark | Use a shortcut in `Tables` |
| One column is missing | The type has no partner in SQL | Change the type in the table |
| Long texts are cut | Text is shown as `varchar(8000)` in endpoints with the older sync | Switch to the new metadata sync, after its check |
| The sync gets slower | Many lakehouses in one workspace, or many small files | Separate workspaces, and care for the files |
| `WHERE name = 'berlin'` finds nothing, but 'Berlin' is there | The default collation is case-sensitive, and cannot be changed later | Choose it before you create the warehouse |

## D. Somebody sees too much, or nothing

| Sign | Cause | Proof | Repair |
|---|---|---|---|
| Row rules work in SQL, and a notebook shows all rows | SQL rules apply only in the endpoint | Same user, both ways | OneLake roles, and the endpoint in user mode |
| A OneLake role does not limit a colleague | They are Contributor or more | Workspace access list | Viewer, or access to the single item |
| Everybody still reads all, although there is a strict role | `DefaultReader` still exists. Roles add up | List of roles in the item | Remove people from it (**changes**) |
| After removing it, nobody can read | They depended on it | The same list | Give them a role of their own first |
| A user sees data through a shortcut, without rights at the target | The item reads as its owner | Access mode, and the kind of Direct Lake | User mode, Direct Lake on OneLake |
| Two roles with different columns and a row rule: error or nothing | This combination is not supported | Roles of the user | One role that holds both rules |

**Trap:** you test as the owner of the workspace. Every check is green, and none of them tested anything.

## E. Warehouse

- **Error 24556 or 24706, "update conflict":** two jobs changed the same **table**, even if they changed different rows. The first one wins. Let them run one after the other, and try again with a pause.
- **A long query on `sys.tables` hangs:** someone changes tables inside an open transaction. Change structures in a quiet time.
- **The plan is bad after a large load:** statistics are updated by the first query that needs them, and that query waits. Update them at the end of the load.

## F. After a deployment

| Sign | Cause | Repair |
|---|---|---|
| The lakehouse in test is empty | Tables and files are never deployed | Code that creates the tables, and a first load |
| Test reads production files | An external shortcut keeps its target in all stages | A variable library with one value for each stage |
| The refresh asks for a password | Credentials, schedules and roles are not copied | A checklist for the first deployment to each stage |
| There are two items with the same name | They were not paired | Check the pairs before you press deploy |

**Never test a cleanup through a shortcut.** Deleting the shortcut is harmless. Deleting a folder **inside** it deletes the original, if you have the rights.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
