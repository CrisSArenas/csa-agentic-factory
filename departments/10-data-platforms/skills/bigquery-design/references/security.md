# Security in BigQuery design

Start with the question "who must **not** see this?". Then take the simplest tool that answers it.

## Which tool?

| Need | Choose | Weak point |
|---|---|---|
| A team reads a whole subject | Grant on the **dataset**, to a group | Everything new in the dataset is visible too |
| Others see a prepared extract | Authorized view or authorized dataset, in its own dataset | Anyone who may change the view can change what is visible. A dataset can hold 2,500 authorized objects |
| The same table, different rows | Row policy | Time and cost can hint at hidden rows. Google advises it only **inside** one organization |
| The same table, one secret column | Policy tag on the column, or masking | One tag for each column. Readers of `SELECT *` get an error, until they name their columns |
| Partners or customers, or the number of rows is secret | **Separate table** | A copy must be kept up to date |
| Nobody may copy data out of the company | VPC Service Controls, with your cloud team (`gcp-architecture`) | Needs planning. It also blocks tools you forgot |

Row policies, policy tags and masking are missing in the **Standard** edition. Check the edition of every project that reads the table, not only of the one that owns it.

## Row policies without a leak

Creating the first policy on a table changes the rule for everybody: whoever is not named sees **zero** rows. Removing the last one turns it around: whoever can read the table sees **all** rows. Both happen at once, and without a message.

```sql
-- 1. Full access first, for loads and support. Otherwise the pipelines see nothing.
create row access policy all_rows on shop.orders
  grant to ('group:data-platform@example.com', 'serviceAccount:loader@example.iam.gserviceaccount.com')
  filter using (true);

-- 2. Then the rule for the business.
create row access policy region_de on shop.orders
  grant to ('group:sales-de@example.com')
  filter using (region = 'DE');
```

These statements **change access**. Show them to the owner first.

**What silently deletes policies:**

- `CREATE OR REPLACE TABLE`, even when it selects from the same table
- Loads and queries that replace the table (`WRITE_TRUNCATE`, `bq load --replace`)
- Copying another table over it, without `--append_table`
- Deleting the table, or letting it expire

`TRUNCATE TABLE` keeps them. So a job for a protected table uses `TRUNCATE` plus `INSERT` in one transaction, or `MERGE`, and never a replace. Look at the SQL that your transformation tool really sends, not at its settings page.

**When you must change the only policy:** first create the new one under another name, then delete the old one. Never use replace on the last policy.

**Also know:**

- Filters in policies do not prune. Users should still filter by date.
- Bytes and plan are hidden for queries on such tables, so your cost reports have a hole there.
- Previews do not work on them. That is right, and not an error.
- Time travel on such a table needs administrator rights.
- A pipeline that **reads** from a protected table gets only its visible rows, without an error. A `MERGE` then quietly loses data. Give it the policy with `true`.
- Do not grant the role `bigquery.filteredDataViewer` by hand. It opens all policies in that place at once.
- Someone who can write to the table can add rows that others trust. Keep writers and filtered readers in different groups.

## Identities

| Who | Gets |
|---|---|
| People | Groups only. `roles/bigquery.dataViewer` on the dataset, `roles/bigquery.jobUser` on the project that pays |
| Pipelines | One service account for each pipeline, with write access to its target dataset only. No key files where a managed identity works |
| BI tools | Their own account. If everybody shares it, row policies see one user, and protect nothing |

The two roles for people are separate on purpose: reading data, and spending money on queries.

## Test it, do not read it

1. Use a test service account for each audience, and sign in by impersonation.
2. Count rows for each audience, and compare with the same filter run by an administrator.
3. Ask for a protected column by name. It must fail, or come back masked.
4. Run the normal nightly job. Then do step 2 **again**. This finds the replace that deletes policies.
5. List what is active, every day, and alert when a protected table has none:

```sql
select table_name, row_access_policy_name, filter_predicate
from shop.INFORMATION_SCHEMA.ROW_ACCESS_POLICIES;
```

Personal data has its own rules for purpose and deletion. Use `data-privacy` for those. Remember that deleted rows stay in time travel for up to 7 days, and then 7 days in fail-safe.

## Checked

Checked on 2026-12-31: [row policies](https://docs.cloud.google.com/bigquery/docs/row-level-security-intro), [good practice for them](https://docs.cloud.google.com/bigquery/docs/best-practices-row-level-security), [column access](https://docs.cloud.google.com/bigquery/docs/column-level-security-intro), [authorized views](https://docs.cloud.google.com/bigquery/docs/authorized-views), [time travel](https://docs.cloud.google.com/bigquery/docs/time-travel), [editions](https://docs.cloud.google.com/bigquery/docs/editions-intro).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
