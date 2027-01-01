# Capacity decisions

## How much air?

| Part | Goal in the busiest minute | Because |
|---|---|---|
| Web programs | 60% processor | One zone may die: with three zones, the two others get 50% more: 60 -> 90 |
| Databases | 50 to 60% | They grow slowly, and change their mind about plans |
| Connections, pools | 70% | Above it, the line begins |
| Disk space | 70%, and 30 days of distance | |
| Queues | Empty again in half of the allowed time | |
| Limits of others | 50% | You cannot change them quickly |

## Larger or more?

| | Larger machine | More machines |
|---|---|---|
| Good | Simple, no change | Survives a loss, grows far |
| Bad | An end, a pause for the change, one point | The program must be able to do it: no state, no local files |
| For | Databases first | Web, workers |

Two to three times larger is often the best answer for a database: one evening, and two years of peace. Splitting a database into several is the **last** step.

## What is asked least, is quickest

In this order:

1. Do not ask: remember in the browser, CDN, in the program
2. Ask once: together instead of 50 times
3. Ask less: only the needed fields, pages
4. Quicker: index, other question
5. Later: queue
6. Only now: larger, more

The first four often bring a factor of ten, and cost a week.

## Autoscaling: for what?

Good for: day and night, slow growth. Not for: peaks within a minute, and not for what is behind. Set by hand: the smallest number (survives a loss), the largest number (**what the database bears**), and the signal (requests for each copy, or length of the queue. Processor only if the work is calculating).

Up quickly, down slowly.

## Numbers to calculate with

Rough values for first estimates. Then measure.

| Thing | Magnitude |
|---|---|
| Reading from memory in the same house | 0.5 ms |
| A simple question to a database with an index | 1 to 5 ms |
| Inside of a region, between zones | 1 ms |
| Europe to the USA and back | 90 ms |
| A web program of normal kind, one core | 50 to 500 requests a second |
| PostgreSQL, one middle machine, simple questions | some thousand a second |
| Useful active connections in PostgreSQL | 2 to 4 for each core |

## How sure is the forecast?

| Past | How far can I look? |
|---|---|
| 4 weeks | 2 weeks |
| 6 months | 2 to 3 months |
| 2 years, with season | a year |

About a third to a half of the time that you have seen. And trends know nothing about the campaign of marketing. Ask **them**: dates of the next six months.

## What does too much cost, what does too little?

An hour down on the large day: ... An additional month of double size: ... Put both numbers side by side. Mostly, the answer is clear: for three weeks a year, generous.

## Checked

Checked on 2027-01-01: [handling overload](https://sre.google/sre-book/handling-overload/), [refusing load](https://aws.amazon.com/builders-library/using-load-shedding-to-avoid-overload/). Goals are common starting values.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
