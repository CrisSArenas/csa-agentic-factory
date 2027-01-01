# Example: a setting that was missing

*Made up, to show the way. The shop, the names and the numbers are invented.*

## The change

Customers can collect their order in the shop. Ready on the branch `pickup`, 180 lines, all tests green "since yesterday".

## Steps 1 to 3

```
$ git fetch origin && git log --oneline HEAD..origin/main | wc -l
7
```

Seven commits behind. After bringing them in: one conflict in `delivery.py`. The others had changed the calculation of shipping costs. Both sides understood, solved, all tests again: 1 red. Collecting in the shop cost 4.90 shipping. Yesterday's green was worth nothing any more.

Reading it through: a `print(customer.email)` from debugging. Out.

## Pull request

What, why, proof, risk. Under "Look here first": the solved conflict. Reviewer: Sam. One question: "What does the customer see if the shop is closed on a holiday?" Nobody had thought of it. The owner: "Show only open days." 25 lines more, tests again, Sam again.

## The way back

Previous version: 3 minutes, tried last week. Data: a new field `pickup_shop`, may be empty. But: orders that were made with "collect" are shown by the **old** version as delivery, and get packed. So going back is not harmless! Solution: a switch which hides the choice. Then the new version can stay, and nobody can choose it.

## The question

> Release of "collect in the shop", commit `c07d5e1`, today at 10:00, for all customers. Risk: orders end up in the wrong place. Way back: switch `pickup` off, works in seconds, tried today in the test system. Not the old version, because it would pack these orders. Sam and I watch until 12:00. May I?

Owner: "Yes."

## Release

Built once, test system, and then the same thing into production. Version on the page: `c07d5e1`. Right.

Main task by hand: order with "collect". The list of shops was **empty**. No error, all numbers green. Customers would have seen an empty list, and given up.

Switch off: 10:06. Nobody had chosen it until then.

## The cause

`SHOP_API_URL` was set in the test system, and was missing in production. The program caught the error and returned an empty list.

Repaired:

1. The owner entered the setting. The agent only named it.
2. At the start, the program checks all needed settings, and refuses with their names.
3. An empty list of shops is an error, and is recorded.

Points 2 and 3 went through the same way: review, checks, question. 15:00 again. List there, order with "collect" goes through, the shop sees it.

## Afterwards

| | |
|---|---|
| 15:15 | 3 orders with "collect" |
| 16:00 | Errors as before, number of other orders as last week |
| Next day | The night job for packing has left out the 11 "collect" orders, as it should |

Changelog and help page updated, ticket closed. For the `learn` skill: "New setting: put it into the list for production in the same pull request."

## What can be learned

- Two minutes of trying found what 600 tests and all alarms did not see.
- The usual way back would have caused harm. This became clear only because somebody had written it down.
- Each "small" step, bringing in main, reading, looking, found something.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
