# Example: 1,140 green tests and a wrong invoice

*Made up, to show the way. The company and the numbers are invented.*

## The reason

A customer got an invoice without the discount for the year. All 1,140 tests were green, coverage 87 percent. It was the third such case in two months. Question of the owner: "What do these tests do all day?"

## What would hurt?

With the owner, 20 minutes: 1. wrong amount, 2. invoice to the wrong customer, 3. invoice twice, 4. invoice missing, 5. somebody sees invoices of others.

## Overview

| | |
|---|---|
| Tests | 1,140: 1,060 small, 74 medium, 6 large |
| Time | 23 minutes |
| Skipped | 31, the oldest for 2 years |
| Three runs | 1,140 green, 2 red, 1 red |

## Breaking on purpose

22 changes, one afternoon:

| Worst thing | Changes | Noticed | Hole |
|---|---|---|---|
| Wrong amount | 8 | 3 | 5 |
| Wrong customer | 3 | 1 | 2 |
| Twice | 3 | 0 | 3 |
| Missing | 4 | 2 | 2 |
| Data of others | 4 | 4 | 0 |
| Sum | 22 | 10 | 12 |

12 of 22 were not noticed.

## Why?

**Discount.** `test_discount` had this form:

```python
expected = calculate_discount(1000, 12)
assert invoice_total(1000, 12) == 1000 - expected
```

`calculate_discount` returned 0 for contracts of exactly 12 months, because `> 12` was written instead of `>= 12`. Both sides used the same wrong function: 1000 - 0 = 1000. Always green.

**Twice.** All tests replaced the queue by a stand-in which delivers each message exactly once. The real one sometimes delivers twice.

**The random red ones.** Two causes. One used the real date and failed on the first day of a month. The other one was no bad test: two workers sometimes took the same job. This was the cause of a double invoice in the spring.

## The plan

| Order | What | Number |
|---|---|---|
| 1 | Repair the double job in the program, test with two workers | 1 |
| 2 | Pass in the clock | 4 tests |
| 3 | New: table with 14 amounts, calculated by the accounting office by hand | 1 |
| 4 | New: the same message twice, one invoice | 1 |
| 5 | New: number of contracts equals number of invoices at the end of the month | alarm, no test |
| 6 | Delete: 190 tests that only check stand-ins, list of what they claimed is attached | -190 |
| 7 | Skipped: 5 repaired, 26 deleted | -26 |

Each new test was seen red. The table of the accounting office was red at two of 14 amounts, and one of them was unknown until then: a rounding.

## After four weeks

22 changes repeated: 21 noticed. The last one is a text in a log line. Time: 9 minutes. Ten runs in a row: same result. 1,140 - 190 - 26 + 2 new + 1 for the job = 927 tests. Fewer tests, more safety.

## What can be learned

- 87 percent coverage was true and said nothing about the discount.
- Expected values belong to somebody who can calculate without the program.
- A randomly red test had reported the real bug for months. It was simply started again each time.
- One of the holes did not need a test, but an alarm.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
