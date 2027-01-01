# Finding it

## By names of columns

```sql
SELECT table_schema, table_name, column_name, data_type
FROM information_schema.columns
WHERE lower(column_name) SIMILAR TO
  '%(name|mail|phone|tel|addr|street|zip|postcode|birth|dob|gender|iban|card|tax|passport|ip|lat|lon|geo|device|cookie|note|comment)%'
ORDER BY 1, 2;
```

Columns called `notes` and `comment` are the worst: there stands everything. "Customer has cancer, please be kind."

## By contents

Count, do not look. How many values have the form?

```sql
SELECT COUNT(*) AS rows_, COUNT(*) FILTER (WHERE comment ~* '[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}') AS with_mail
FROM orders;
```

Likewise telephone numbers, IBAN, numbers of cards (with check digit). Tools: Presidio, services of the clouds (Macie, Sensitive Data Protection, Purview), classification in Snowflake and BigQuery. They find forms, and no meaning.

## Where nobody looks

| Place | |
|---|---|
| Logs, traces | Whole requests, addresses with `?email=` |
| Error service | Contents of variables |
| Analysis of visitors | Recordings of what is typed |
| Warehouse | Raw layer with everything, forever |
| Files | Exports in `Downloads`, in storage, in tickets |
| Queues | Side queue with originals |
| Search, caches, vectors | Text of documents |
| Prompts and answers | Kept for improving, at you and at the provider |
| Backups | |
| Mails | Table as an attachment |

## Special kinds

Health, religion, origin, politics, sexuality, union, biometric data, crimes, children. In many countries with far stricter rules. Can also be **derived**: order of a certain medicine, place on Friday noon each week.

## The list

| Data | Where | What for | Who sees it | Goes to | Ends |
|---|---|---|---|---|---|
| Mail | `customers`, newsletter tool | Invoice, login | Support | Newsletter service | 24 months after the last order |
| Exact place | `trips` | Return of the bicycle | Nobody | | 48 hours |
| Comment | `orders.comment` | Delivery | Warehouse | Warehouse (data) | 90 days |

Lines without "what for" are the first ones to go.

## Keep it current

New columns with such names: a check in the pipeline asks the author "personal? what for? until when?". Once a quarter, search for contents again.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
