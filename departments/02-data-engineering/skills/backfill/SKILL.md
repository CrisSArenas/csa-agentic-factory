---
name: backfill
description: "Calculates or repairs past data in controlled portions: exact range, saved old state, same code as the daily run, a trial, progress that can stop and continue, load limits, comparison of totals and word to the users. Use when new logic must apply to old data, when a fault left holes or wrong values, when filling a new column, loading years of history, or reprocessing after a source was corrected."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Backfill

To change the past is the most dangerous normal work with data. Numbers that people have printed, paid and sent change afterwards. It runs for hours, beside daily business, over millions of rows, and halfway through something happens. So: small portions, each one counted, the old state kept, and everything can stop at any moment.

## When to use

- New rule shall hold for old data too
- Holes or wrong values after a fault
- A new column needs values for old rows
- Years of history are loaded
- The source has corrected something

The daily run itself: `build-pipeline`. Changing the form of a table: `schema-change`.

## Safety first

| Free to do | Needs a yes, in writing |
|---|---|
| Counting, a trial in a copy | Changing production |
| | Changing numbers that were already reported, paid or given to authorities |

Never: messages, mails, bookings, webhooks again for old rows. Find out **before** what hangs on the table and wakes up.

## Steps

### 1. Should it be?

Who needs the old values, and how far back? "13 months for the comparison with last year" is another job than "since 2016". Sometimes the best answer is: from today on, and a line in the chart.

### 2. Exact range

Which rows, by which rule? Count them. "2026-02-03 until 2026-05-11, 4 stores, 412,880 rows." Write it down.

### 3. What wakes up?

Triggers, queues, change data capture, caches, mails, reports, models, other teams. For each one: switch off, let through, or tell them.

### 4. Keep the old state

Copy of the piece, or a snapshot, with a date until when it is kept. And **try** the way back.

### 5. The same code

As the daily run, with the date as an input. A second script "only for the old things" will be different by some cents. Did other rules hold back then (tax, currency)? Then the rule of **then**.

### 6. A trial

One day, by hand compared, line by line. Then one month. Measure: rows per minute, load. From it: how long will it all take, what does it cost?

### 7. Portions

Each one some minutes, closed in itself, replaces its piece. State in a table: [record](references/running.md). Newest first, if people need those.

### 8. Be kind to the others

Pause between portions. Watch: response time, delay of the copies, locks. Too high: wait by itself. At night, and not on the last day of the month.

### 9. Check each portion

Rows, sums before and after, and the difference **explained**. Not explained: stop.

### 10. Say it

Before: what will change, by how much, from when on. After: done, sums, what is different. Who has a printed number will ask.

## Done when

- Each portion is recorded, and its difference explained
- Stopped and continued once, on purpose
- Nothing was sent out again
- Users know it. The copy has a date for deletion

## Common mistakes

- One `UPDATE` over 40 million rows.
- Today's tax rate for 2019.
- "Runs since Friday", and nobody knows how far.
- 60,000 customers get the mail for their order of last year.
- The daily run writes into the same piece at the same time.

## Files

| Open | When |
|---|---|
| [references/running.md](references/running.md) | Portions, record, pauses, continuing |
| [references/compare.md](references/compare.md) | Before, after, explain the difference |
| [references/failures.md](references/failures.md) | Too slow, half, wrong, sent out |
| [references/example.md](references/example.md) | 99 days with the wrong time zone |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
