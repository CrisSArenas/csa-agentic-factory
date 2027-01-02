---
name: access-design
description: "Designs who may see and do what inside an application, decides it in one place on the server, and proves it with a second user. Use for roles, teams, tenants, sharing, admin areas, 'users can see other people's data', rights for each record, API access for partners, support staff who act for customers, or rights that are spread over the whole code."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Access design

The most frequent serious mistake in applications is simple: a person changes a number in the address and sees the record of someone else. No tool finds it reliably, because a tool does not know whose record it is. This skill writes that knowledge down, puts the decision into one place, and proves it.

## When to use

- New roles, teams, customers, sharing or an admin area
- "Customers can see foreign data"
- Checks are spread over 60 routes
- A partner, an app or an agent gets access
- Support staff should act for customers
- Not for signing in. That is `login-protection`. Not for rights in a cloud: `cloud-identity`

## Safety first

| Free to do | Needs a yes from the owner |
|---|---|
| Writing the table, reading code, tests with invented users | Taking rights away from real people |
| A check that only writes to the log | Switching the check from logging to refusing |
| Looking at who has which role | Opening real customer records to "try it" |

If you find that foreign data **was** visible, stop and call `soc-lead`. It is an incident, not a task.

## Steps

### 1. Name the people and the things

People: visitor, customer, member of a team, administrator of a team, support, partner, program. Things: order, invoice, file, comment. Use the words of the business.

### 2. Write the table

One line for each thing and action, one column for each kind of person. Take [the form](assets/RIGHTS-TABLE.md). Allowed are three answers: **yes**, **no**, and a condition such as "own team". Let the owner sign it. Empty fields mean no.

### 3. Find the owner of each thing

For each record it must be possible to ask: whose is this? If the table has no such column, add it now. Files, exports and notifications need an owner too. They are forgotten most often.

### 4. Choose the model

Most applications need two questions: does the record belong to the customer of this person, and does the role allow the action? When each model fits: [models](references/models.md).

### 5. Put the decision into one place

One function or one layer that every way goes through: page, interface, app, export, job, search. The best place is the query itself, because then a foreign record is never even loaded:

```sql
SELECT * FROM invoices WHERE id = $1 AND customer_id = $2   -- $2 comes from the login, never from the request
```

Nothing allows it: refuse. An error while checking: refuse too.

### 6. Answer without telling

For a foreign record answer exactly like for one that does not exist: 404, the same text, about the same time. Otherwise a stranger can count your customers.

### 7. Prove it with a second user

Two invented customers, each with one record. For each line of the table a test with the right person and one with the wrong person. The wrong one is the important one. Include lists, search, export, files and old versions of the interface.

### 8. Bring it into an old application

First only write to the log: "would refuse". Look at the log for two weeks, including one month end. Repair the table or the code. Then switch to refusing, one area at a time.

## Done when

- The table is signed, and every field has an answer
- There is one place for the decision, and a search finds no way around it
- For each line a test with the wrong person was red before and is green now
- Changes of rights are written to the log, with who, whom and when

## Common mistakes

- Hiding a button and calling it a right.
- Taking the customer or the role from the request.
- Checking the single record, and forgetting the list, the search and the export.
- "Administrator" as the answer to every missing right.
- Long random numbers as the only protection. They make guessing harder, and links are forwarded.

## Files

| Open | When |
|---|---|
| [references/models.md](references/models.md) | Roles, relations, attributes, tenants: which one? |
| [references/failures.md](references/failures.md) | Foreign data is visible, or the right people are locked out |
| [references/example.md](references/example.md) | A grown application gets one place for rights |
| [assets/RIGHTS-TABLE.md](assets/RIGHTS-TABLE.md) | The form |
