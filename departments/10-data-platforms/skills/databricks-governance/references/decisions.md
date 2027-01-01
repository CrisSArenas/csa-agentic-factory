# Decisions about access

## Where to put a grant

| Level | Good for | Danger |
|---|---|---|
| Catalog | `BROWSE` for everybody, all rights of the owning group | `SELECT` here opens every schema, also the ones of next year |
| Schema | The normal place for readers | A sensitive table that lands here later is open at once |
| Table | One exception, with an end date | Fifty such exceptions, which nobody understands any more |

If you need more than about ten grants on single tables in a schema, the schema is cut wrong. That is a rule of thumb. Move the tables and not the grants.

## Owner or `MANAGE`?

| | Owner | `MANAGE` |
|---|---|---|
| Can read and change the data | Yes | No, but can give this right to itself |
| Can give rights and drop the object | Yes | Yes |
| How many | One: a person, a group or a service principal | Several |

So `MANAGE` is not a harmless right. Treat it like ownership when you count who could reach the data. For daily administration, give `MANAGE` to a small group, and keep the owner as a second group that people enter only when needed.

To only **look** at settings, for example for an audit, there is `READ METADATA`: it shows grants, filters and policies, without the data.

**Views are special.** A user of a view needs no right on the tables behind it, because these are checked with the rights of the view's **owner**. Policies on the tables are still checked for the person who asks. So the owner of a view must be a group that may see exactly what the view shows.

## Policy, filter, mask or view?

```
Is the same kind of data in several tables, or will it be?
|-- yes -> ABAC policy on the catalog or schema, found by a governed tag
`-- no  -> Does the rule join other tables, or change the shape of the data?
           |-- yes -> a view for this group, and no right on the table
           `-- no  -> a filter or mask on this one table
```

| | Policy by tag (ABAC) | Filter or mask on a table | View |
|---|---|---|---|
| New tables | Covered as soon as they are tagged | Each one by hand | Each one by hand |
| Can the table owner remove it? | No, if it is set higher up | Yes | Does not matter |
| Exceptions | `EXCEPT` in the policy | Inside the function | In the grants |
| Copies, sharing, cloning | Possible for exempt identities | Not possible | Possible on the table behind |
| Needs | Databricks Runtime 16.4 or serverless | 12.2 (standard access) or 15.4 (dedicated) | Nothing special |
| Old runtimes | Are refused | Get no data | Work |

**Facts that decide many cases:**

- None of them gives access. The user still needs the three grants.
- For one user, only **one** row filter can apply to a table, and one mask to a column. Two different ones at the same time give an error, and not the stricter of the two.
- `MERGE`, old versions, clones and search indexes have limits on protected tables. Check the list before you protect a table that a pipeline writes to.
- Limits at the date below: 100 policies for a catalog, 100 for a schema, 50 for a table, 20 principals in one policy. So name groups, not people.

## The function behind it

| Do | Because |
|---|---|
| SQL, short, few arguments | It runs for each row. Python is slower |
| A safe answer when something is missing | Write "show only if", never "hide if". An empty value must hide |
| The same type as the column | Otherwise values are converted, or become empty without an error |
| Functions that cannot fail, such as `try_divide` | A function that can fail blocks optimizations |
| Keep the function in a schema that only the governance group can change | Who changes the function changes the rule |

```sql
CREATE FUNCTION gov.rules.hide_text(v STRING) RETURNS STRING RETURN '***';

CREATE POLICY hide_email ON CATALOG sales_prod
COLUMN MASK gov.rules.hide_text
TO `account users` EXCEPT `pii-readers`, `sales-pipelines`
FOR TABLES
MATCH COLUMNS has_tag_value('pii', 'email') AS c
ON COLUMN c;
```

Should people be able to **join** on a hidden value? Then a fixed mask is wrong, because all values become equal. Use a keyed hash, and keep the key away from the users. A hash without a key can be guessed for mail addresses and phone numbers.

## Tags

- Use **governed** tags: they have a list of allowed values and of people who may set them. Policies need them.
- One key with a few values, such as `pii`: `email`, `phone`, `name`, `id`. Not ten keys.
- Tables inherit the tag of their schema and catalog. **Columns do not.**
- It can take a few minutes until a new tag works. Do not test in the same second.
- Never put personal data into a tag. Tags are plain text and may be copied around the world.
- For columns nobody has looked at, give new tables a tag such as `classification = unverified`, and a policy that closes them until someone has checked.

## Which catalogs for which workspace?

By default, a catalog can be used from **every** workspace on the same metastore. Bind production to the production workspaces. This works even when somebody gave a wrong grant. You can also bind it read-only, for example so that analysts read production from their own workspace.

## External programs

An engine outside Databricks needs `EXTERNAL USE SCHEMA`, and only the catalog owner can give it. `ALL PRIVILEGES` does not include it, on purpose. Give it to one service principal, on one schema. Row filters and masks need extra support in such engines, so test it there as well.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
