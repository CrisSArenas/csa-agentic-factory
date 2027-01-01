---
name: fabric-lakehouse
description: "Plans, builds and repairs analytics on Microsoft Fabric: OneLake, the choice of lakehouse, warehouse or eventhouse, shortcuts and mirroring, capacity size and throttling, Direct Lake models, workspaces, deployment and security. Use when someone works with Fabric or OneLake, asks 'lakehouse or warehouse', gets CapacityLimitExceeded or 'Your organization's Fabric compute capacity has exceeded its limits', sees slow Direct Lake reports, missing tables in the SQL analytics endpoint, or a user who sees too much."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Fabric lakehouse

In Fabric all engines share two things: one storage (OneLake) and one budget of compute (the capacity). Most trouble comes from there. A notebook can slow down a report that has nothing to do with it, and a rule that protects a table in SQL can be invisible to Spark.

Not connected to or approved by Microsoft.

## When to use

- A new solution on Fabric, or a review before production
- Requests are delayed or refused, or the capacity looks too small
- A Direct Lake report is slow, old or fails to refresh
- Someone must not see some rows or columns
- Not for moving an old warehouse here. Use `platform-migration`, and come back for the target design
- Not for table format questions alone. Use `lakehouse-tables`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Reading the Capacity Metrics app, item settings, table history and file counts | Resizing, pausing or resuming a capacity. Pausing takes everything on it offline, and bills the open usage at once |
| Queries on development data | Capacity overage, on-demand billing, surge protection |
| Testing as a user who must be refused | Workspace roles, OneLake roles, and the access mode of a SQL endpoint. The mode change cancels **all** running endpoint queries in the workspace |
| | `VACUUM` with less than 7 days, and deleting **inside** a shortcut: this deletes the original |

## Steps

### 1. Ask the five questions

1. Who writes the data, and with which language: Spark or T-SQL?
2. Who reads it, with which tool, and how fresh must it be?
3. Who must not see something?
4. Which region? Direct Lake models and SQL connections across regions do not work.
5. Which capacity pays, and what else runs there?

### 2. Choose the store

```
Events with a time, in a stream, searched by time and text?  -> eventhouse
An application writes single rows?                           -> SQL database in Fabric
Your team writes T-SQL, or changes several tables at once?   -> warehouse
Spark, files, mixed formats, or not sure?                    -> lakehouse
```

Mixed is normal: lakehouses for raw and cleaned data, and a warehouse for the last layer. All of them keep open tables in OneLake, so no copy is needed between them. An eventhouse shares its data there only after you switch it on.

### 3. Bring data in without a copy, if you can

Shortcut, mirroring or load: see [decisions](references/decisions.md). Write down for each shortcut **whose identity** reads the target.

### 4. Cut the workspaces

A workspace is the border for roles, for the git branch and for the capacity. So one for each stage (development, test, production), and for each layer when different teams own them. Production workspaces get groups and a workspace identity, and no single persons.

### 5. Build the tables for their readers

- Spark tables: default file sizes of runtime 2.0, auto compaction on, no partitions without a reason.
- Direct Lake reads the table: switch on V-Order for it. It is **off** in new workspaces, and makes writing about 15% slower.
- SQL endpoint: text columns from a lakehouse can be cut at 8 KB, and comparing is case-sensitive by default.
- Every table gets maintenance, unless it is in a warehouse, which does it alone.

### 6. Choose the Direct Lake type

For new models take **Direct Lake on OneLake**. It never falls back to slow queries, so problems show as errors and not as slowness. But it does not know SQL rules for rows. If the protection lives in the SQL endpoint, it is not active there. Check the limits for your capacity size: number of files, row groups and rows.

### 7. Set security in one place

Decide for **OneLake roles** or for **SQL rules**, and test every other way in. Admin, Member and Contributor see everything, whatever the roles say. Readers are Viewers, or get single items.

### 8. Size the capacity

Add the compute hours of all background jobs in 24 hours, and divide by the size of the capacity times 24. Stay below about 70%, as a rule of thumb, so that people still have room. The method, the limits and the emergency steps are in [capacity](references/capacity.md).

### 9. Deploy

Git and deployment pipelines move definitions, and **never data or permissions**. So tables are created by code in the repository. After each deployment, check connections, shortcuts, refresh schedules and roles in the target.

### 10. Prove it

- The same number from Spark, from SQL and from the report, for one day
- A user who must be refused tries all three ways
- Capacity below the limit on the busiest day, seen in the metrics app
- A second run of the load changes nothing

## Done when

- Store, mode of each shortcut and place of the security rules are written down with a reason
- The report shows the newest load, and nobody has to press refresh
- The background share on a normal day is known, and an alert goes to a person
- A deployment to test was done once from git, with an empty target

## Common mistakes

- Making the capacity larger before looking at which item uses it.
- Giving Contributor to people who only read, because "the Viewer could not see the table".
- Row rules in the SQL endpoint, and believing that notebooks follow them.
- One workspace for everything.
- Pausing a throttled capacity in the middle of the day, without knowing that it also sends the bill.
- Testing the report as administrator.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose store, shortcut, Direct Lake type, workspace cut or security model |
| [references/capacity.md](references/capacity.md) | Throttling, sizing, or "what happens when we are over 100%" |
| [references/failures.md](references/failures.md) | You have a message or a wrong result |
| [references/example.md](references/example.md) | You want to see a complete case |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
