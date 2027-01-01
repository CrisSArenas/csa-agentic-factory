# Example: a new payment provider, while the shop runs

*Made up. The arithmetic is real.*

## 1. First plan, from the head

```
1. Build the new provider   2. Change the database   3. Change the checkout
4. Write tests              5. Switch over
```

When does one see something? After step 3. What if it does not work? "Then we repair it." 900 orders a day.

## 2. Looked at the real thing

- Payment is called from **six** places, and not from one. Two are jobs for refunds
- Tests: 14, and all of them replace the provider with "ok"
- In the database: the number of the payment is 20 letters long. Numbers of the new one have 36

And the unknown things:

| | |
|---|---|
| Can the new one give back money for payments of the old one? | Probably not |
| Which cards do our customers have? One kind is missing at the new one | ? |
| How does it tell us that a payment was successful, if the customer closes the window? | By a call to us. Do we have a place for it? |

## 3. Second plan

| # | Task | Owner | Needs | Check | Risk |
|---|---|---|---|---|---|
| 1 | Trial: one payment and one refund in the test account of the new one | backend-builder | | Both seen in its page | low |
| 2 | Count: kinds of cards of the last 90 days | sql-tuner | | Table | low |
| 3 | One place `payments.charge()` for all six, still with the old provider | backend-builder | | Same tests, `grep` finds no direct call | high |
| 4 | Number up to 64 letters, new field `provider` | pipeline-builder | | Migration there and back on a copy | high |
| 5 | New provider behind the same place, switched off | backend-builder | 1, 3, 4 | Tests with real answers from its test system: paid, refused, twice, late | high |
| 6 | Entrance for its calls, with signature | backend-builder | 1 | Wrong signature refused, same call twice: one payment | high |
| 7 | 5 employees pay with it | | 5, 6 | 5 payments, 1 refund, sums in accounting | high |
| 8 | 5% of customers, two days | | 7 | Share of success not worse by more than 0.5% | |
| 9 | 50%, then all | | 8 | The same | |
| 10 | Old one only for refunds, 180 days | | 9 | | |
| 11 | Old one away | | 10 | No call for 30 days | cannot be undone |

Joining: 1, 2, 3 and 4 run at the same time. They share no file.

## 4. What the order brought

**Task 1**, day one, 15:00: a refund in the new one needs another number than the one that we get when paying. It comes only with the **call to us** (task 6). If we had found this in step 5 of the first plan, 900 payments a day would have been there without the number that is needed for giving money back.

**Task 2:** the missing kind of card: 3.1% of payments. 900 x 0.031 = 28 a day. Question to the owner: lose it, or keep the old one for it? "Keep." So task 10 changed: old one stays for this card. One line in `payments.charge()`. Found on day one, and not by 28 angry people.

**Task 3** changed nothing for anybody, and made all others small. It went live on day 2. Calm.

## 5. The moment when the plan was changed

Task 8, second day: success 94.1% with the old one, 92.6% with the new one. Worse by 1.5. By plan: back. One setting, one minute.

Why? 11 of 14 more refused ones came from people with a bank in one country, where the second question of the bank is answered by app. Our time limit was 5 minutes, the old provider had 15. Changed. Again 5%: 94.3%.

Without a limit in the check, somebody would have said: "1.5% is surely chance."

## 6. Time

| | Planned | Real |
|---|---|---|
| Until 5% | 6 to 9 days | 8 |
| Until all | 12 to 15 | 16 |
| Payments lost | 0 | 14 refused ones, 9 of them paid later |

The first plan had said: 5 days. It would have been 5 days until the evening on which everybody calls.

## What to notice

- The two most important finds came from the smallest tasks, on day one.
- Task 3 did "nothing", and carried all others.
- Each step could be the last one for a while.
- "Remove the old one" has become "never completely". The plan could bear that.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
