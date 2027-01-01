---
name: performance
description: "Makes something measurably faster, lighter or cheaper: one number and a goal, a repeatable measurement with real data sizes, a profile that shows the largest part, one change at a time, and a limit so that it stays fast. Use when users wait, pages feel slow, a job does not finish in time, memory runs full, costs grow, or before a large increase in users."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Performance

The most common mistake in performance work is to begin with the solution. People optimize what they know, and not what takes the time. So the order is fixed: **measure, find the largest part, change one thing, measure again, stop.** Stopping belongs to it. Faster than necessary costs time and makes the code harder to read.

## When to use

- Users complain, or a limit is exceeded, or a bill grows
- A job needs longer each week
- A sale or a launch is coming and nobody knows what the system can take

Only the database: `sql-tuning`, `postgres-tuning`. Cost of AI calls: `ai-cost`. How much is needed for next year: `capacity-planning`. Following a request through many services: `distributed-tracing`.

## Safety first

Never put load on a production system without permission, a time window and a stop button. Load on foreign services (payment, mail) is forbidden: use stand-ins. Profiles and traces can contain personal data and keys. Saving answers (cache) for signed-in users is a classic way to show somebody the data of others.

## Steps

### 1. One number, one goal

"Slow" becomes "the order page needs 4.1 seconds for 95 of 100 requests, goal 1 second". Ask why this goal. Without a goal you will never be finished.

### 2. Who waits, and how often?

Saving 2 seconds on something that is used 10,000 times a day is worth more than 30 seconds in the night. Write both numbers down.

### 3. Measure repeatably

One command, real data sizes, the same environment. Several runs, middle value **and** range. Commands for each area: [measuring](references/measure.md). For whole commands: `scripts/bench.py`.

### 4. Find the largest part

With a profiler, a trace or timestamps. Write the parts as a table that adds up to the whole. If something is missing, you have not found it yet.

### 5. Calculate the possible gain

A part that takes 20 percent can save at most 20 percent. Is the goal not reachable this way? Then look for another way before you begin.

### 6. Choose the simplest change

```
do it not at all  >  do it less often  >  do it later  >  do less of it  >  do it side by side  >  do it faster
```

Typical ones in [causes and repairs](references/causes.md).

### 7. One change, measure again

Same command, same data. Is the gain larger than the noise? If not, take it back. Then all checks: fast and wrong is worthless.

### 8. Stop or go on

Goal reached? Stop. Otherwise start again at step 4, because now a different part is the largest one.

### 9. Keep it fast

A limit in CI or an alarm in operation, with some room for noise. Note the numbers in the change.

## Done when

- Before and after were measured in the same way, with the range
- The goal is reached, or it is written down why not
- All checks are green, and results are the same as before
- Something will report it when it gets slow again

## Common mistakes

- Cache over a slow query. Now it is slow sometimes, and wrong sometimes.
- Measuring on the fast laptop, with 50 rows, beside the server.
- Looking at the average. The ones who complain are in the slowest 5 percent.
- Three changes at the same time. Which one helped?
- Larger machine before looking. It hides a loop for three months.
- Working for a week on a part that takes 3 percent.

## Files

| Open | When |
|---|---|
| [references/measure.md](references/measure.md) | Commands and rules for honest numbers |
| [references/causes.md](references/causes.md) | Usual causes with their repairs |
| [references/failures.md](references/failures.md) | Noise, no gain, only in production, cache trouble |
| [references/example.md](references/example.md) | An order page from 4.1 to 0.6 seconds |
| `scripts/bench.py` | Compare two commands, with the range |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
