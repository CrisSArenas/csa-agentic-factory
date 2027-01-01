# "Show me everything. Delete everything."

Times and exceptions are set by the law in your country. Ask somebody who knows it. Here: how it technically works.

## Is it really them?

Not by mail from an unknown address. Within the account, or by a way that is already known. Do not demand **more** data than you have (no passport for a newsletter). People try to get data of others in this way.

## Finding

One number for a person, with which everything can be found: `customer_id`. List of all places from [find](find.md), each with a query. Also: old mails, guest orders with the same address, tools of others.

## Giving out

All that you have, in a readable form, with an explanation. Without data of **others**: messages contain two people.

## Deleting

| Kind | |
|---|---|
| Not needed any longer | Delete the row |
| Must be kept (invoices) | Keep **only that**, locked, with an end date. Say it |
| Needed for sums | Cut the connection: `customer_id` -> empty, free texts away |
| At others | Send the order, collect the confirmation |

Order: first switch off new things (newsletter, sync), then the copies, last the source. Otherwise a nightly job brings it back.

```
request r_118, customer c_8841
  shop database     done      3 rows, 2 kept (invoices until 2034)
  warehouse         done      raw layer too
  search            done
  newsletter tool   sent      confirmed 14 May
  error service     by itself after 30 days
  backups           by themselves after 35 days, on the list for restoring
```

## Backups

Nobody cuts single persons out of them. Usual: they run out after N days, **and** there is a list of deleted numbers that is applied after each restoring. Tried? Keep only numbers on this list.

## Raw layer and logs of changes

"Never changed" and "must be deleted" contradict each other. Solutions: short times for raw data with persons; persons apart, connected by a number; or for each person an own key, and the key is thrown away: then all copies are unreadable.

Table formats with versions (Delta, Iceberg, Snowflake time travel): deleted rows still exist in old versions, until they are tidied up. Look up the times.

## Models

Nobody can simply take one person out of a trained model. So **before** training: is it allowed, can it go without persons? Keep which data went in. Search with vectors: delete the piece and its vector, that is easy.

## Try it

Invent a customer "Test Deletion 7". Orders, calls support, subscribes, writes a comment with the name in it. Delete. Then **search** for the name, the mail and the number everywhere. What do you find? There is always something the first time.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
