# Example: wrong by one cent, on some days

*Made up. The arithmetic is real.*

## 1. The report

> "The sum in the daily report does not fit to the bank. Not always. Sometimes one cent, sometimes three. Since weeks. We correct it by hand."

Three people have already "repaired" it: rounding added (twice), a tolerance of 5 cents in the comparison.

## 2. Make it visible

Data of 60 days: bank against report. Query, one line:

```
18 of 60 days are different.  Differences: +1, +1, -1, +2, +3, -1 ...
```

So 30%. A command that shows it: `report --day 2026-04-14` says 18,204.37, bank says 18,204.36.

## 3. Make it small

14 April: 412 payments. Half: still different. Ten halvings later: **two** payments.

```
order 88121:   3 articles x 4.35 = 13.05,   discount 15%
order 88140:   the same
```

Bank: 11.09 each. Report: 22.19 for both together. 2 x 11.09 = 22.18.

Now it is on a page of paper.

## 4. Causes

| Possible | If true | Result |
|---|---|---|
| `float` | 13.05 x 0.85 is not exactly 11.0925 | It is a decimal number in the database. **No** |
| Rounding in different places | Each one rounded: 11.09. Sum rounded: 22.185 -> 22.19 | **Fits** |
| Payment twice or missing | Differences would be large | No |

13.05 x 0.85 = 11.0925. The checkout rounds each order: 11.09. The report adds first (22.185) and then rounds: 22.19 (or 22.18, depending on the rule for the half).

## 5. Does it explain everything?

- Why not always? Without discounts, nothing after the second digit. Days with discounts: 20 of 60. Of these 18 different. And the two others? Calculated: the parts cancel each other out. Good
- Why also minus? If the cut-off parts are above half. Good
- Why "since weeks"? Discounts exist since 2 March. First different day: 3 March. Good

Three times yes. Before, each of the "repairs" had explained only one day.

## 6. On and off

Order without a discount: equal. With 15%: different. With 10%: 13.05 x 0.9 = 11.745 -> also. With 20%: 10.44, no difference. As predicted.

## 7. Repair at the source

What is the truth? What the customer **paid**. It is stored: `paid_cents`. The report had calculated it again, from price and discount. So:

```diff
- SELECT SUM(ROUND(price * quantity * (1 - discount), 4)) ...
+ SELECT SUM(paid_cents) ...
```

And the two old "repairs" and the tolerance: out. The tolerance had also hidden something else: on 9 April, 4 cents were a real missing payment of 0.04? No: looked up, a refund of a test. Harmless. But it **could** have been one.

## 8. Lock, and look around

Test: three orders with 15%, sum equals the sum of payments. Red with the old query, green with the new one.

Same pattern: `grep "1 - discount"`: 5 places. Invoice PDF: shows 11.09, good. **Commission** of sales people: calculates again. Difference since March over all: 31 cents. Repaired anyway, told them.

60 days again: 0 different.

## 9. Counted

| | |
|---|---|
| Searching | 1 h 10 |
| Correcting by hand, before | 15 min x 18 days |
| Three "repairs" before | About a day |

## What to notice

- Ten halvings made two lines from 412.
- "Does it explain everything?" separated the cause from three that only fitted.
- The repair was: calculate **less**.
- The tolerance of five cents had switched off the only alarm.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
