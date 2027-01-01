# Writing comments and the report

## The form of a comment

One comment has one problem. It has four parts: **level, place, what happens, what would help.**

> **Must fix** `cart.py:41` Two quick clicks apply the coupon twice. Both requests pass the check on line 38 before one of them writes on line 41. I got a total of 60.00 instead of 80.00 with two parallel calls. A unique rule on `(order_id, coupon_id)` would stop it.

The reader knows where, sees that it is real, and has a way forward. The author may choose a better way.

## Before and after

| Weak | Better |
|---|---|
| "This is wrong." | "With an empty list, line 12 divides by zero. Try `average([])`." |
| "Why did you do this?" | "I do not see why the cache is cleared here. Is it for the price change in line 88?" |
| "We never do it like this." | "`users.py:20` already has `find_active()`. Using it would keep the filter in one place." |
| "Maybe there is a race." | "Question: can two workers take the same job between lines 30 and 34?" |
| "Please add tests." | "No test fails when I delete line 52. That line protects the customer filter." |
| "Nit: rename." | Leave it out, or propose a rule for the formatter |

## Tone

Write about the code, never about the person. "This function returns" and not "you forgot". Praise only what is real, and name it: "The unique rule in the migration is what makes this safe." One true sentence is worth more than "great work".

## What does not belong in a review

- Things a formatter or a linter can decide
- Old problems that the change did not touch. Write them down as their own task
- A new design. If the approach is wrong, say this in the first comment and stop the detailed reading
- The same remark ten times. Write it once: "also at lines 40, 77 and 91"

## The report

```
Verdict:      not ready            Commit: 4f2a91c   Base: origin/main
Goal:         customers can use one coupon for each order
Must fix:     1. cart.py:41  coupon counts twice with two quick clicks
Should fix:   2. no test for an expired coupon
Questions:    3. may a coupon be combined with the staff discount?
Notes:        none
Good:         amounts are whole cents everywhere
Ran:          npm test (212 passed), two parallel calls by hand
Not checked:  the mail template, old browsers
Look again:   after 1 and 2, lines 30-60 only
```

The verdict comes first, because many people read only the first line. Each blocking item has a number, so that the answer can point to it.

## Answering the answer

| The author writes | You do |
|---|---|
| "Fixed in 9ab12cd" | Read that commit, run the case again, then close it |
| "Does not happen, because..." | Check the reason. If it is true, take the item back openly |
| "Later" | Fine for "should fix", with a task and a name. Never for "must fix" |
| "I disagree" | Exchange facts once. Then the owner decides. See [failures](failures.md) |

## Small changes

For ten lines you do not need the whole form. Two sentences are enough: the verdict, and what you tried. But also for ten lines: open the callers.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
