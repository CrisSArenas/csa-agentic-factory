# Runbooks, severity, messages

## The template

One page. Readable on a phone.

```
# CheckoutBudgetFast

Means for users: more than 1 of 70 orders fails right now.
Since:           see graph [link]. Comparison with last week [link].

## First (2 minutes)
1. Is there a release in the last 2 hours? [link]  -> yes: go back: [button or command]. Then read on.
2. Is the payment provider ill? [status page] [our graph by provider]  -> yes: flag `pay-second` on. Needs no yes.
3. Database full or slow? [graph]  -> yes: page "orders-db".

## It is smaller when
Error rate below 0.5% for 10 minutes.

## Call somebody when
- after 20 minutes it is not smaller: second person
- data look wrong or are missing: owner of the orders, at any hour
- more than 30 minutes: voice, message to customers

## Do not
- restart the database. It takes 15 minutes until it is quick again
- bring messages back from the failure queue before the cause is known. They would pay twice

Owner: team shop.  Tried on: 2026-04-14, by somebody from team search, 9 minutes.
```

## Good and bad

| Bad | Good |
|---|---|
| "Check the logs" | The query, as a link, and what one should see |
| "Restart if necessary" | When is it necessary, with which command, what is lost |
| "Contact Tom" | "Call the group `payments`" |
| Four pages of architecture | In another document |
| The last change was three years ago | Date of the last trial |

A step that is the same each time and needs no decision: let a machine do it. Then the page gets shorter.

## Severity

| | Means | Who | Message |
|---|---|---|---|
| 1 | Most users cannot do the main thing, or data are lost or visible to others | All who are needed, at once | Within 30 min, then each 30 |
| 2 | An important part is ill, or there is no detour | First and second | Within an hour |
| 3 | Annoying, with a detour | In working hours | Only to those who ask |

If in doubt: the higher one. Going down is easy. Three are enough.

## Messages to customers

Each one has: what does not work, **for whom**, what you can do meanwhile, when we write next.

> **10:42** Since 10:20, some payments by card fail. Payment by invoice works. Orders that you see as "confirmed" are safe. We write again at 11:15 at the latest.

- No guess about the cause. No "a small number", if you do not know it.
- Keep the promised time, also if there is nothing new: "We are still working on it. Next at 11:45."
- At the end: "Since 11:31, everything works. 212 payments failed. Nobody was charged twice. We will write by Friday what happened."
- No blame on others. "Our provider" sounds like an excuse, and the customer pays **you**.

## Legal clocks

If data of people may be affected: in the EU, 72 hours to the authority, counted from when you know it. Other duties (NIS2, DORA for finance, contracts) have shorter first messages, some within 24 hours. So the responsible person is called on the first day, and not after the review. What counts for you is decided by a lawyer.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
