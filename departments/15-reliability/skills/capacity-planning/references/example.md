# Example: Black Friday, and a pool of 20

*Made up. The arithmetic is real.*

## 1. The question

Ten weeks before. Last year: 9,000 orders, 40 minutes down. This year, marketing expects double. "Are 12 machines instead of 6 enough?"

## 2. The load

Last year, busiest minute: 190 requests a second **came**, and the system could do 150. This year x 2 = 380. Plus air for a surprise: we plan for 380 and test to 570 (x 1.5).

Mixture from the log: 74% looking, 17% searching, 7% cart, 2% buying.

## 3. Calculate, before testing

| Part | Calculation | Limit |
|---|---|---|
| Programs, 6 machines | 45 a second each, measured | 270 |
| **Connections to the database** | 6 x 20 = 120. A request holds one for 0.35 s on average: 120 / 0.35 | **343** |
| Database, processor | 38% at 120 a second, straight line to 70% | 221 |
| Payment | 2% of 380 = 7.6 a second. Contract: 10 | fine, and tight |
| Search | 17% of 380 = 65. Known: 400 | fine |

So three things are below 380. First the database, then the programs, then the connections. Twelve machines instead of six only solve the second one. And they make the third one worse for the first: 240 connections at a database that is already at its end.

## 4. Round one: why is the database at 38% already?

Top questions: one makes 61% of the work. "Similar products", on **each** page. 30 ms, and the same for all visitors.

Kept for 10 minutes, with random additions. Database at 120 a second: 38% -> 16%. New limit: 120 x 70 / 16 = 525. And a request now holds its connection for 0.12 s: 120 / 0.12 = 1,000.

One day of work.

## 5. Round two: the test

| Load | Done | p95 | Database | Program | |
|---|---|---|---|---|---|
| 100 | 100 | 180 ms | 14% | 31% | |
| 200 | 200 | 210 ms | 27% | 60% | |
| 300 | 288 | 1.9 s | 38% | **88%** | Bend |
| 400 | 281 | 6.2 s | 37% | 95% | 11% errors, stopped |

As calculated: programs at about 270 to 290. With 12 machines:

| Load | Done | p95 | Database | |
|---|---|---|---|---|
| 400 | 400 | 230 ms | 52% | |
| 500 | 500 | 260 ms | 64% | |
| 570 | 541 | 2.4 s | 69% | Search: line in one pool of 20 |

There it is, the pool of 20. Not at the database: at the **search**. Nobody had it in the table, because we had only asked how much the search itself can do. 570 x 17% = 97 a second x 0.2 s = 19.4 at the same time. Pool: 20. Raised to 50.

Third round: 570 a second, p95 290 ms, no errors.

## 6. And above it?

At 800: first try, everything stands still, also after the load was gone. The circle. So:

- Entrance: at most 600 a second, the others see a waiting page with a place
- "Similar products" and "last seen" can be switched off
- Patience for the search: 1 second instead of 30

Fourth round at 800: 600 served, p95 340 ms, 200 wait.

## 7. The day

| | Expected | Real |
|---|---|---|
| Busiest minute | 380 | **455** |
| Orders | 18,000 | 19,700 |
| Database at most | 50% | 59% |
| Down | 0 | 0 |
| Waiting page | no | 6 minutes, at 20:01, 1,900 people |

Why the waiting page, at 455? It came by a newsletter: 640 a second, for 40 seconds. Too short to be seen in the minute.

Price: 6 more machines for 3 weeks: 420. Ten days of work.

## What to notice

- Doubling the machines alone would have failed. The calculation showed it on paper.
- The day with the 30 ms question was worth more than all machines.
- The test found one pool that no one had thought of.
- The system at 800 was the most important test.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
