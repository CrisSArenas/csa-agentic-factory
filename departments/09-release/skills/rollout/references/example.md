# Example: a new payment provider

*Made up, to show the way. The shop, the provider and the numbers are invented.*

## The change

New provider, lower fees. 8,000 payments each day. In the test system everything works.

## What could go wrong?

| Worst first | Noticed by |
|---|---|
| Paid, but no order | Comparison of both lists, each hour |
| Charged twice | The same comparison |
| Cards of one country are refused | Success by country |
| Slow at checkout | p95 |
| Refund does not work | Trial by hand, each step |

The comparison of the lists did not exist. It was built **first**, and tried with the old provider for a week: found 2 open cases which nobody had known about.

## The way back

Switch `new_payments`, off means: old provider for new payments. Payments already started are finished with the new one. Refunds go to the provider which received the money, this stands at the order. Tried in the test system: on, pay, off, refund. The refund went to the **wrong** provider. Repaired, before one customer was affected.

## The plan

| Step | Who | At least | Go on | Stop |
|---|---|---|---|---|
| 1 | Team, real cards, 1 euro | 1 day | 20 payments, 5 refunds | Any difference |
| 2 | 1 % | 2 days | Success at most 1 point below the old one | 3 points below, or 1 case without an order |
| 3 | 10 % | 3 days | the same, also by country | the same |
| 4 | 50 % | 4 days, with a weekend | the same | the same |
| 5 | 100 % | 30 days | Accounting confirms the end of the month | |

Approved by the owner, together with the accounting office.

## The course

**Step 2.** 160 payments in two days. New 94 of 100 successful, old 95. Comparison: 0 open. Go on.

**Step 3.** On the first day 800 payments:

| | New | Old |
|---|---|---|
| All | 93.1 % | 95.0 % |
| Country A | 95 % | 95 % |
| Country B | 95 % | 95 % |
| Country C | **71 %** | 95 % |

1.9 points worse: not enough for a stop by the total number, but no "go on" either. The table by country showed it at once. At 1 percent, there had been 13 people from country C in two days, and nobody had seen it.

Decision of Ana, 16:40: off. The rule "also by country" counts: 24 points below. 64 payments from country C in one day, 18 or 19 refused instead of 3.

## The cause

Cards from country C need one more confirmation by the bank. The new provider expects a setting for it, which was missing. In the test system, all test cards were from country A.

Repaired, test cards from all countries where more than 1 percent of the customers live. **Again from step 1**, and not from step 3: the payment way had changed.

## The end

Step 3: country C 94 percent. Step 4: one Monday with p95 of 1.9 seconds, before 1.7. Inside the agreement. Step 5: end of the month, the accounting office finds a difference of 0.00.

Switch and old provider were taken out 30 days later, on the day which had been in the plan from the start. 1,100 lines less.

## What can be learned

- The refund mistake came from trying the way back, and not from any test.
- The total was "nearly good". The group was broken.
- The most useful part was the comparison of both lists, and it stays.
- Nobody argued at 16:40. The stop value had been decided two weeks before.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
