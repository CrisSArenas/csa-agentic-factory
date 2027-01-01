# Example: the queue that grows each night

*Made up. The arithmetic is real.*

## 1. The alarm

2:40. "Oldest message in `invoices`: 28 minutes." Each night since Thursday. In the morning, it is empty again. The night shift has written: "Resolves by itself."

It resolves by itself **later each day**: Thursday 5:10, Friday 5:50, Monday 7:27. One day soon, it will meet the working day.

## 2. Account, region, state

```
$ aws sts get-caller-identity ...    shop-prod, role reader
$ region eu-central-1
```

| | Day | Night |
|---|---|---|
| Messages coming in | 300 a minute | 2,000 a minute, from 2:00 to 3:00 |
| Receivers (Lambda) at once | 20 | **50, exactly flat** |
| Time for one message, p50 | 1.1 s | 4.9 s |
| Errors | 0 | 0 |

Two strange things. A flat line at 50, and the work takes 4.5 times as long.

## 3. The flat line

`reserved concurrency = 50`, set on purpose in 2025, to protect the database. A comment in Terraform says so. Good. So do not simply raise it!

What can 50 do? 50 x 60 / 4.9 = 612 a minute. 2,000 come. Every minute, 1,388 more are waiting. After an hour: 83,000. Then 300 a minute come in and 612 are done, so it needs 267 minutes more: until 7:27. That fits.

And with 1.1 seconds? 50 x 60 / 1.1 = 2,727 a minute. **Enough.** So the limit is not the cause. The time is.

## 4. Why 4.9 seconds?

| Theory | If true, I would see | Found |
|---|---|---|
| Database is full | Processor high | 31% |
| Cold starts | Many `Init Duration` | 50 of 120,000 |
| Waiting for a lock | Wait events in Insights | **`Lock:transactionid`, 46 of 50 sessions** |
| Foreign API | Time in the trace | Not called |

They wait for each other. For which row?

`UPDATE customers SET last_invoice_at = ... WHERE id = ...`. At night come the invoices of **one** large customer: a marketplace with 90,000 invoices. All of them change the same row. So only one at a time, no matter how many receivers.

Since Thursday? CloudTrail: no change in AWS. Releases: Thursday, 16:20, "show date of last invoice". There it is.

## 5. Stop the pain

Going back with the release? It contains four other things that the customers see. The smaller step: switch off this one line with a flag. With a yes at 3:20.

| | 3:15 | 3:30 |
|---|---|---|
| Time for one | 4.9 s | 1.0 s |
| Ready each minute | 612 | 2,940 |
| Queue empty | (7:27) | 3:54 |

## 6. The right repair

The date is not written by each invoice. A job takes the newest date for each customer every 5 minutes. One `UPDATE` instead of 90,000.

Not done: raising the 50. Then 200 would have waited for the same row, with 200 connections. That would have hurt the shop too.

## 7. The alarm

"Oldest message" was the right number. But "resolves by itself" made it worthless. New rule: if the same alarm comes three times, it is a **task**, and not a note.

And a new line in the test: the trial data gets one customer with 50,000 invoices. All trial data had been evenly spread. Real life never is.

## The report

> **Cause:** since Thursday, each invoice changes the row of its customer. One customer has 90,000 a night, and they wait in line.
> **Effect:** invoices up to 5 hours late. Nothing lost, nothing twice: compared 118,240 messages with 118,240 invoices.
> **Repaired:** 3:25 by flag, in the code since Tuesday.
> **Not checked:** the same pattern in `orders`. Task for Wednesday.

## What to notice

- The flat line was a true fact, and not the cause.
- More receivers would have made it worse.
- "Resolves by itself" had a trend. Three points were enough to see it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
