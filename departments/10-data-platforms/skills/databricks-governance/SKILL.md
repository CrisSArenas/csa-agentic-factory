---
name: databricks-governance
description: "Sets up and checks who may see and change data on Databricks with Unity Catalog: grants, owners, groups, tags, ABAC policies, row filters, column masks, lineage and audit logs, and moves tables off the Hive metastore. Use when someone gets INSUFFICIENT_PERMISSIONS or cannot see a table, wants to hide personal data or rows, asks who has access or who read a table, prepares an audit, or plans a migration to Unity Catalog."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Databricks governance

Good governance on Databricks is short enough to read: groups and not people, grants high in the tree, one rule for each kind of sensitive data, and a test as a user who should be refused. The last point is missing almost everywhere.

## When to use

- Access for a new team, domain or program
- Hide rows or columns from some users
- "Who can see this?" and "Who has seen this?"
- A move from the Hive metastore, DBFS mounts or table ACLs
- Not for what the law asks about personal data. Start with `data-privacy`
- Not for cloud roles and storage accounts. Use `cloud-identity`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| `SHOW GRANTS`, `DESCRIBE`, `SHOW EFFECTIVE POLICIES`, information schema, audit and lineage tables | `GRANT`, `REVOKE`, change of owner |
| Testing policies in a development catalog | Creating, changing or removing a policy, filter, mask or governed tag |
| | Anything for `account users`, `ALL PRIVILEGES`, `MANAGE`, `EXTERNAL USE SCHEMA` |
| | Dropping old tables or switching off the Hive metastore |

Two warnings. A `REVOKE` can stop jobs at night, so look first who used the right. And a tag is a **security setting** here: who changes a tag changes who sees the data.

Never copy real values into a report. Name the column, not its content.

## Steps

### 1. Draw the picture as it is

Run the three scripts. They show objects owned by people, wide grants, and who really read a table. Then answer:

- Which groups come from the company directory, and which were made by hand in a workspace?
- Who are the account admins, metastore admins and workspace admins? Are these groups, and are they small?
- What is still in `hive_metastore`? Unity Catalog does not protect that.

### 2. Put owners in order first

Owners can give rights to others, so a wrong owner breaks every other rule. Production catalogs, schemas and tables belong to a **group**. Who creates an object owns it, so this comes back. Repeat the check each month.

### 3. Give rights high up, and only what is needed

To read one table a user needs **three** things: `USE CATALOG`, `USE SCHEMA` and `SELECT`. This is useful: as long as the schema is closed, a table owner cannot open a table to outsiders by accident.

| Group | Gets |
|---|---|
| Everybody | `BROWSE` on the catalog: find and ask, but see no data |
| Readers of a domain | `USE CATALOG`, and on the schema `USE SCHEMA` and `SELECT` |
| Builders | Rights in the development catalog only |
| The job's service principal | `MODIFY` in production. Nobody else |

Grants on a schema also cover tables that come later. That is the goal for readers, and the danger for sensitive tables. So sensitive tables get their own schema or a policy.

### 4. Protect sensitive columns and rows

Choose with [decisions](references/decisions.md). In short: several tables with the same kind of data need **one policy by tag** on the catalog. One special table can have its own filter or mask.

1. Agree on few tags with fixed values, and on who may set them.
2. Write the function, simple and in SQL.
3. Create the policy `TO` a group, `EXCEPT` the pipelines that must see the real data.
4. Decide what happens to columns that **nobody has tagged yet**. Without an answer, each new column is open.

### 5. Test as three people

| Identity | Must see |
|---|---|
| A user with the right | The real value |
| A user with access to the table, but not to the sensitive part | The mask, or fewer rows |
| A user without any right | An error |

Also read the tables **behind**: views, copies, extracts and search indexes. A mask on the source does not cover a copy that was made by an exempt identity.

### 6. Make it visible later

Who read or changed it: `system.access.audit` and the lineage tables. Save the three checks as a monthly query with a named reader. Put policies, grants and tags into code, such as bundles or Terraform, so that a change has an author.

### 7. Move old tables

Follow [migration](references/migration.md). Order: people and groups, storage, tables, code, and the old metastore last.

## Done when

- No production object is owned by a person
- The three identities were tested, and the refusal was seen
- Each exception in a policy has a name, a reason and a date for the next look
- New and untagged columns have a rule
- What the logs cannot show is written down

## Common mistakes

- Testing as an admin or owner only. They see everything, so each rule looks broken or looks perfect.
- Masking the source, and forgetting the pipeline: its identity is masked too, and writes the stars into silver for good.
- Giving `ALL PRIVILEGES` because one right was missing. It also covers rights that will be invented later.
- Setting a tag on a table and expecting it on the columns. Columns do not inherit tags.
- Believing that lineage is complete, and dropping a table because "nobody uses it".

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | You choose owners, grants, policy, filter, mask or view |
| [references/failures.md](references/failures.md) | Someone sees too much, too little or an error |
| [references/migration.md](references/migration.md) | Tables must leave the Hive metastore |
| [references/example.md](references/example.md) | You want to see a complete case |
| `scripts/1_owned_by_people.sql` | Objects that belong to a person. Read-only |
| `scripts/2_wide_grants.sql` | Rights that are too large. Read-only |
| `scripts/3_who_used_it.sql` | Who read or wrote one table. Read-only |

Databricks publishes its own agent skills and MCP servers. Use them for live access when they are installed.

Not connected to or approved by Databricks.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
