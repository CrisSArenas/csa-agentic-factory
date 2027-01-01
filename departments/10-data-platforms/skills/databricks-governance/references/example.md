# Example: hide mail addresses, and the stars that stayed

*The company and the numbers are made up. The arithmetic is real.*

## The request

> "Analysts may use customer data, but must not see mail addresses. Please mask the column in `customers`."

## 1. The picture as it is

| Question | Found |
|---|---|
| Where are mail addresses? | In 6 tables of the catalog `crm_prod`, and not only in `customers` |
| Who can read them? | The group `analysts` (84 people), through `SELECT` on the schema `silver` |
| Who owns the tables? | Four belong to `crm-data`, two to a person who left in May |
| Who really read them in 90 days? | 31 people, 4 jobs and 1 dashboard |

So a mask on one table would have left five tables open.

**Proposal to the owner:** one policy by tag on the catalog, and owners in order first. Yes on Tuesday.

## 2. What we built, in `crm_dev` first

The development catalog has the same number of rows, with invented addresses. Real ones do not belong there.

1. Governed tag `pii` with the values `email`, `phone` and `name`. Only `data-stewards` may set it.
2. The tag on 6 columns.
3. One function and one policy:

```sql
CREATE POLICY hide_email ON CATALOG crm_dev
COLUMN MASK gov.rules.hide_text
TO `account users` EXCEPT `pii-readers`
FOR TABLES
MATCH COLUMNS has_tag_value('pii', 'email') AS c
ON COLUMN c;
```

## 3. The first test, with three identities

| Identity | `crm_dev.silver.customers` | Expected? |
|---|---|---|
| Member of `pii-readers` | Real address | Yes |
| Member of `analysts` | `***` | Yes |
| A user without rights | Refused | Yes |

It looked finished. But the plan also says "read the tables behind", so we ran the pipeline once more.

## 4. The surprise

After the run, `gold.customer_contacts` had `***` for `pii-readers` as well. The first idea in the team: the function is wrong, or the exception does not work.

| Idea | If true, I would see | Found |
|---|---|---|
| The exception does not work | `pii-readers` see `***` in silver as well | No, silver shows the real value. **Idea given up** |
| The stars are **stored** in gold | An exempt admin also sees only one value | Yes |

```
SELECT count(*), count(DISTINCT email) FROM ...

silver.customers         2,310,448 rows   2,298,900 different addresses
gold.customer_contacts   2,310,448 rows           1 different address
```

The pipeline runs as the service principal `crm-pipeline`. It belongs to `account users`, and so it is under the policy. It read stars, and wrote stars. In production this would have destroyed the contact list of the service team over night.

## 5. The repair

1. The column in gold got the tag `pii = email` **first**. Otherwise, the next run would have put real addresses into an open table.
2. `crm-pipeline` was added to `EXCEPT`.
3. The gold table was built again, in development.

| | Before | After |
|---|---|---|
| Different addresses in gold, for `pii-readers` | 1 | 2,298,900 |
| What `analysts` see in gold | `***` | `***` |

## 6. Production

Done in this order, with a yes for each step: owners, tags, a wait of ten minutes, policy, test with three identities, pipeline run, same test again. Two analysts had used the address to **join** two tables. They now use `customer_id`, which both tables already had.

## The report

> **Works now:** mail addresses in 6 tables and 1 gold table are hidden for everyone outside `pii-readers` (9 people).
> **Proof:** three identities, before and after a pipeline run. The query and the results are attached, without real values.
> **Exceptions:** `pii-readers` and `crm-pipeline`. Next look: 1 June.
> **Found on the way:** two tables belonged to a person who left. They now belong to `crm-data`.
> **Not solved:** 14 files with addresses were exported to a shared folder in the last 90 days. A policy in Databricks does not reach them. This needs a decision from you.
> **Not checked:** text fields such as `notes`, where people may have typed an address.

## What to notice

- The request named one table. The data was in seven places.
- The first test was green, and the design was still wrong. The second run showed it.
- "One different value" was the proof. It took one query, and not a discussion.
- The two open points are in the report, and not hidden in a ticket.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
