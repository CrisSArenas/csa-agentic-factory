# Numbers that decide

## Which ones

| Kind | Example | Notices |
|---|---|---|
| Errors | Share of requests that fail | Crashes |
| Speed | p95 in milliseconds | Load, queries |
| The main thing users do | Completed orders for each 100 started ones | Silent damage |
| The worst case | Orders without payment | What may never happen |

The third one is the most important. A button that cannot be seen makes no errors, and is quick.

## Go on, wait, stop

Three areas, and not two:

| Area | Example for errors (old: 0.4 %) |
|---|---|
| Go on | up to 0.5 % |
| Wait and look | 0.5 to 0.8 % |
| Stop | above 0.8 %, for 10 minutes |
| Stop at once | a single case of the worst thing |

Write it down before step 1, and let the owner confirm it.

## Compare at the same time

Not "today against last week": weather, weekday and advertising are different. But: group with the new one against group with the old one, in the same hour. For a canary, also give the old group a **fresh** start of the same size, otherwise you compare a warm server with a cold one.

## How long?

Two questions:

**1. Have enough people been there?** A rule of thumb: if something usually happens at a rate of `p`, and you see nothing in `n` cases, then the real rate is probably below `3 / n`. So with 300 orders without an error, up to 1 percent of errors is still possible. If you want to exclude more than 0.1 percent, you need about 3,000 clean cases.

**2. Did everything happen once?** Night job, end of the day, renewal of the sign-in, a Monday morning, the end of the month. If the dangerous thing only comes at the end of the month, then one of the steps must include it.

Made-up calculation: 20,000 orders a day. 1 percent are 200 a day. For 3,000 cases this takes 15 days, and with 10 percent 1.5 days. So go to 10 percent as soon as 1 percent was calm for one day, and stay **there** longer.

## Look in groups

Before each enlargement: country, device, browser, old and new customers, size of the customer. One group at zero disappears in an average of 99 percent. Do not look at 200 groups, though: then one is always red by chance. Choose the five to ten which are really different.

## When the numbers are small

For 50 customers, percentages are of no use. Then look at each single case: read the logs, call the people, compare results by hand. Steps are "customer A, then three, then all".

## Automatic stop

Worth it if it has to go quickly, and the value is reliable: errors and speed. Let the machine only go **back** on its own. Enlarging is done by a person, until there is long experience with it. Try the automatic stop once with an artificial error.

## Writing it down

```
10:00  step 2, 1 %     by: Ana
11:00  errors new 0.4 / old 0.4, orders 71.8 / 72.1 of 100, worst case 0    stay
next day 10:00  236 orders, all fine    -> step 3, 10 %   by: Ana
```

Five lines are enough. In an incident, they are worth gold.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
