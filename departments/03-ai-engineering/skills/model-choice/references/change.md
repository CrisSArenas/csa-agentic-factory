# Changing

## Before you need it

- Name, effort, limits in one setting: `SUPPORT_MODEL=...`
- Exact version where the provider offers one, and no "latest"
- List: which feature uses which model, until when is it offered? The providers publish dates
- Alarm 90 days before
- Cases and one command
- The name that the **answer** contains goes into the log. It sometimes differs from the requested one

## The same provider, new version

1. Read its guide for changing: what no longer exists, what behaves differently? Settings often disappear (temperature, fixed thinking budgets, begun answers)
2. Cases with the old one: baseline of today
3. New one with an unchanged prompt. Errors first, then quality
4. Read differences: longer, shorter, calls more tools, asks more?
5. Take away old crutches from the prompt
6. Count tokens anew: limits, price, cut off answers
7. 5% of real traffic, compare, then the rest
8. Back must be possible for two weeks

## Other provider

In addition: form of tools and messages, pictures, system prompt, structured output, caching, limits for requests, errors, contract for data. A layer that hides everything hides also what makes one good. Hide only what you need: "give me an answer for this task".

Running conversations: thinking parts and tool calls of one model often cannot be continued by the other. Finish old ones with the old one.

## Outage

| | |
|---|---|
| Short error | Again, with pauses and chance, two to four times |
| Longer | Second choice, **tried before** with the cases, and with a prompt of its own |
| All | Honest sentence, take the request, do it later |

Practise it once a quarter: switch off the first choice for an hour.

Where data may go holds for the second choice too. At night at 3, nobody asks.

## What changes silently

The same name, other behavior, happens with names that point to the newest one, and with things around it (tools, search). Therefore run 20 cases each day. Cheap, and you know it before the customers.

## Own ones (open weights)

Nobody switches them off. But: holes in the serving software, new cards, and after a year the free ones are much better. `open-models`.

## Decision, written down

```
Support mails: model A, effort low. Decided 2027-01-10 by C.
Because: 91% (limit 90), 0 promises, 0.013 per mail, p95 4.4 s
Not B: 2 wrong promises. Not C: data outside of the EU
Look again: new version, more than 5,000 mails a day, or 2027-07
Second choice: B with the lock in code, tried 2027-01-09
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
