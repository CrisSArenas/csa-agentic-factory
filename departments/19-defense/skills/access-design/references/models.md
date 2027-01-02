# Which model fits

Begin with the smallest one that can answer your table. You can add to it later. Starting with the largest one costs months and makes questions hard to answer at night.

## The four models

| Model | The question it answers | Fits | Price |
|---|---|---|---|
| Owner | Is this record yours? | Notes, orders of a private customer | Almost none |
| Roles | Does your role allow this action? | Few kinds of staff with clear jobs | Roles multiply: "editor, but only for Spain" |
| Relations | How are you connected to this record? | Teams, folders, sharing, documents | Needs a clear picture of the connections |
| Attributes | Do person, thing and moment fit the rule? | "Only in office hours, only below 1,000" | Hard to see who may do what |

OWASP recommends relations and attributes over pure roles for applications that grow, because a role says nothing about **which** record. In practice, "owner plus a few roles" covers most products well.

## Several customers in one system

| Way | Separation | Price |
|---|---|---|
| A column `customer_id` in each table, and every query uses it | By code | One forgotten query is enough for a leak |
| The same, plus rules in the database (row level security) | By the database | The database must know who is asking, in each connection |
| A schema or database for each customer | By structure | Updates and reports over all customers get harder |

For most products the second way is the best trade. With PostgreSQL:

```sql
ALTER TABLE invoices ENABLE ROW LEVEL SECURITY;
ALTER TABLE invoices FORCE ROW LEVEL SECURITY;
CREATE POLICY own ON invoices USING (customer_id = current_setting('app.customer_id')::uuid);
```

Set the value inside the transaction with `SET LOCAL`, otherwise a pooled connection keeps the value of the person before. The program must not log in as the owner of the tables or as a superuser, because these may skip the rules.

## Sharing by link

A link is a key that people forward. So it has its own right (read only), an end date, and a list where the owner can see and withdraw it. For sensitive things it also asks for a login.

## Support that acts for customers

Support needs access, and customers need to trust it. Four rules: only with a reason, only for a limited time, visibly for the customer, and each action in the log with **both** names. Passwords and payment data stay closed also for support.

## Programs and agents

A program gets its own identity and its own line in the table. If an agent acts for a person, both rights count: what the agent may do **and** what this person may do. The smaller one wins.

## Official pages

Checked on 2027-01-01: [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) by OWASP, [API1:2023](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) about rights for each record, [row security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) in PostgreSQL.
