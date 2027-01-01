# Example: the same task, two briefs

*Made up.*

## The situation

Orders sometimes appear twice. I have been searching for an hour. My suspicion: the button can be pressed twice. I want to give it away.

## Brief 1

> "Orders are sometimes double. I think it's the button, users click twice. Please fix it, and write tests."

What came back after 25 minutes:

> "Fixed! The button is now disabled after the first click. I added 3 tests. All tests pass. ✅"

Checked:

- Difference: button off after clicking. Two of the three tests check that the button is off
- Table of double orders, last week: 41. Distance between both: in 38 cases exactly 30 seconds
- Who clicks exactly 30 seconds later, 38 times?

So: nice, and not the cause. My opinion came back with tests around it. Next day: 6 double ones.

## Brief 2

```
Task:      Find the cause of double orders. Do not repair yet.
Why:       Customers are charged twice. 41 cases last week, each costs support 20 minutes.
Read:      src/orders/**, src/payments/**, worker/**
Data:      ./double-orders.csv  (ids and times, no names)
Change:    nothing
Ruled out: nothing. I have a suspicion, and do not tell it, so that you look freely.
In doubt:  write it down, go on.
Done when: one cause explains at least 38 of the 41, and you can show it with a test
           or with a calculation.
Return:    cause in one sentence, proof, file:line, what it does NOT explain. At most 25 lines.
```

What came back after 18 minutes:

> **Cause:** the worker takes an order again if it was not confirmed after 30 s (`worker/queue.ts:61`). The payment provider sometimes needs longer. Then the same order is processed a second time. Nothing recognizes it as the same one (`orders/create.ts:88` makes a new id each time).
>
> **Proof:** distance in 38 cases is 30.0 to 30.4 s. In the log of the provider, these 38 had answer times above 30 s. Test `worker/double.test.ts` (not in the repository, added below): provider answers after 31 s -> two orders.
>
> **Not explained:** 3 cases with 2 to 4 s distance. Perhaps a double click. I have no proof for it.
>
> **Not looked at:** the app. Is it in another repository?

## Checked

1. Answer to my task? Yes
2. Test run by myself: two orders. Yes
3. Changed: nothing. Yes
4. Samples: `queue.ts:61`: `visibility = 30`. Yes. Two cases from the CSV against the log of the provider: 31.2 s and 44 s. Yes
5. Not done: said

## Third brief: repair

To another one (builder), with this report as "Read", and the check:

> Done when: provider answers after 31 s -> **one** order. The same request twice -> one order, second answer equal. Migration there and back on a copy.

And the review went to a third one, who got only the change and the goal. Find of the review: the key against doubles is valid forever, and a customer can order the same thing **on purpose** again tomorrow. Right! Key now from the number of the cart.

## Afterwards

| | Brief 1 | Brief 2 |
|---|---|---|
| Time for writing | 1 min | 9 min |
| Time of the helper | 25 | 18 |
| Double ones in the next week | 39 | 0 after the repair (and the 3 by click: the button was useful too) |

## What to notice

- "I think it's the button" cost a week.
- "Explains at least 38 of 41" made a pretty wrong answer impossible.
- "What it does not explain" was the most honest line, and brought the button back into it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
