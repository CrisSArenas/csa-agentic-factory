---
name: data-quality
description: "Makes wrong data visible before people decide with it: measures what is normal, writes few checks that matter, stops or warns, gives each alert an owner and a first action, and proves the checks by breaking data on purpose. Use when a number was wrong and nobody noticed, for tables that feed reports, money or models, when alerts are ignored, or when a source changes without a word."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Data quality

Wrong data does not crash. It looks just like right data, and people decide with it. Mostly a customer or the boss finds it, weeks later. The aim is not perfect data. The aim is: **we know it before they do**, and we can say which numbers are touched. Ten checks that somebody believes in are better than 400 that send mails.

## When to use

- People, money or models rely on a table
- A number was wrong for weeks
- Alerts that nobody reads
- The source changes things silently
- Somebody asks: "Can I trust this?"

Repairing the past: `backfill`. Two reports with two numbers: `data-model`, failures. Security alarms: `detection-rules`.

## Safety first

Checks only read. Large checks cost money in a warehouse: only ask the new piece. Examples of bad rows in messages: without names, mails or numbers of persons.

## Steps

### 1. What would hurt most?

Ask the users: "Which wrong number would cost you money, or make you look bad?" Three to five answers. Begin there, and not with "all columns".

### 2. What is normal?

Measure 60 to 90 days: rows for each weekday, share of empty values, smallest, largest, usual middle, number of kinds, delay. [Profile](references/checks.md).

### 3. Six questions for each table

Has it come? All of it? Each only once? Do the connections fit? Are the values possible? Does the sum fit to the source?

### 4. Stop or warn?

| | |
|---|---|
| **Stop** | Wrong is worse than late: keys double, zero rows, sum is off. Yesterday's table stays |
| **Warn** | Strange, but possible. Somebody looks today |
| **Note** | Only in the table of results |

### 5. Limits from the weekday

"Rows within 70 to 140% of the middle of the last eight Mondays." Not "more than 1,000". Holidays in the calendar.

### 6. Owner and first action

At each check: who, and the first thing to look at. Without it, do not switch it on.

### 7. In the right place

At the entrance (is it what was agreed?), before publishing (may they see it?), at the end (does it still fit to the source?).

### 8. Break it

On a copy: delete half, double a day, empty a column, exchange two columns, add a zero. Does the right check turn red? A check that you have never seen red does not exist.

### 9. Tell the users

A sign at the report: "State: today 6:10, complete" or "Store 12 is missing". Honest signs make trust.

### 10. Tidy up once a month

Which ones were red, and what was done? Three times red and nothing done: change it or delete it. And each found fault that no check saw: one new check.

## Done when

- The three to five painful numbers each have a check that **was seen red**
- A person, and a first action, at each alert
- Fewer than about five alerts a week, and most of them were real
- Users see the state of the data

## Common mistakes

- `NOT NULL` on 200 columns, and nobody compares the sum.
- Fixed limits that are red at each holiday.
- All into one channel that is muted.
- Checked after publishing.
- Asking for 100% from a source that does not have it.

## Files

| Open | When |
|---|---|
| [references/checks.md](references/checks.md) | Queries for the six questions |
| [references/contracts.md](references/contracts.md) | Agreements with those who deliver |
| [references/failures.md](references/failures.md) | Too many alerts, or the wrong ones |
| [references/example.md](references/example.md) | A price list with one zero too few |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
