# Example: 1,140 type errors, without a rewrite

*Made up. The arithmetic is real.*

## 1. The start

A service for bookings, 61,000 lines, five years old. `strict: false`, 412 times `any`, 290 times `as`. Each week some `Cannot read properties of undefined`. Proposal: rewrite, four months.

## 2. Measure

`strict: true`, once, without repairing: 1,140 errors. By kind:

| | Number |
|---|---|
| Possibly `undefined` or `null` | 655 |
| Without a type (`implicit any`) | 372 |
| Rest | 113 |

And the faults of the last half year, 38 in the list. Where did they come from?

| | |
|---|---|
| Data from outside in another form than believed | 23 |
| Forgotten `await` | 6 |
| `undefined` inside | 5 |
| Logic | 4 |

23 of 38 would **not** have been found by `strict`. There was an `as Booking` behind each `JSON.parse`. So the border comes first, and not the 1,140.

## 3. Border, one week

14 places where data come in: 9 routes, 3 foreign services, one queue, the environment. Each one gets a schema. At first it does not refuse, but only **logs** differences.

After three days in the log: 1,900 differences. Almost all of two kinds:

- A partner sends `"price": "12.50"` as text. The code calculated `price + fee` = `"12.502"`. In 31 bookings. Nobody had noticed
- `birthday: ""` instead of missing

Schemas adapted (`z.coerce` with a limit at the partner, empty becomes `undefined`). Then refuse, with a clear message.

Faults in the next four weeks: 2. Before: about 6 in four weeks.

## 4. Forgotten `await`

Lint rule `no-floating-promises`: 44 places. 35 harmless (log, statistics), and 9 not: e-mails whose errors disappeared. In the log of the mail service: 212 mails in the last year that never went out.

## 5. The 1,140

A file `strict-todo.json` lists 318 files that may have errors. All new and all others: none. The pipeline compares the number:

| Week | Errors | |
|---|---|---|
| 0 | 1,140 | |
| 2 | 790 | `noImplicitAny` in 40 helpers solves 350. Types flow |
| 6 | 410 | Rule: who touches a file, repairs it |
| 14 | 0 | Two people, half a day each week |

Most frequent repair: a type with five optional fields became three clear states. That took away 180 questions for `undefined` at once.

## 6. Speed

`tsc` took 94 seconds. Two things: version 7 (11 s), and `include` had also read the `dist` folder (7 s).

Over version 6, as recommended: it reported 23 places with old settings. Without this step, version 7 would have simply refused them.

## 7. After half a year

| | Before | After |
|---|---|---|
| Faults in production, a month | 6.3 | 1.1 |
| `any` | 412 | 9, each with a reason |
| Type check | 94 s | 7 s |
| Work | | about 30 days |
| Rewrite | 4 months, planned | Nobody asks anymore |

## What to notice

- The list of faults decided the order, and not the list of errors.
- Logging first, then refusing. The partner would have been down otherwise.
- The number may only fall. That is why it reached 0.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
