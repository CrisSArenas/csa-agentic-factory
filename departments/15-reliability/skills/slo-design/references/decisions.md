# SLO decisions

## How many nines?

| Goal | In 30 days | What it demands |
|---|---|---|
| 99% | 7 h 12 min | Nobody at night. Repair in the morning |
| 99.5% | 3 h 36 min | Alarm in the daytime, going back quickly |
| 99.9% | 43 min | On-call, going back within minutes, several copies |
| 99.95% | 21 min 36 s | Goes back by itself, several zones, tested |
| 99.99% | 4 min 19 s | No human is fast enough. Everything must repair itself |
| 99.999% | 26 s | Telephone networks. Not you |

The person who is woken needs 5 minutes to the computer and 15 to understand. So from 99.95% on, only machines hold the goal.

Three questions for the right one: When did users complain in the last year? What costs an hour? What do the things **between** you and the user reach (their mobile network has 99.5%)?

## Internal tools, and free ones

99% is honest. Say it. People plan with it, and you sleep.

## You need others

Your service needs A, B and C for each request, each 99.9%:

```
0.999 x 0.999 x 0.999 = 99.7%
```

So you cannot promise 99.9%. Three ways: lower the goal, do not need one of them (remember, ask later, show less), or agree with A, B, C on better goals. First find out if it is "must" or "nice". Recommendations on a product page are nice.

## Which SLI for which thing?

| Thing | SLI |
|---|---|
| Web, API | Good and quick / all. Two limits for time: 95% under 300 ms, 99% under 1.5 s |
| Login, payment | Successful attempts / serious attempts. Look at the business number too: orders in this minute, compared with last week |
| Queue | Done within 5 minutes / all |
| Batch | Ready on time: yes or no, for each day. 30 days have only 30 events: one miss is 3.3% |
| Data | Share of rows that are complete and fresh |
| Mobile app | Starts without a crash, measured at the phone |
| AI answers | Technically good, **plus** quality by sample. Two separate goals |

## Few visitors

40 requests in a night. One error is 2.5%, and the alarm rings. Ways: longer time, artificial requests each minute, several similar services together, or only an alarm after three errors. And honestly: perhaps no alarm at night.

## By events or by time?

| | |
|---|---|
| By events: good / all | Fair: a fault at noon costs more than at night. The normal case |
| By time: good minutes / all minutes | For contracts, and for services with few visitors. A minute is bad when more than X% fail |

## Contract (SLA)

- One step weaker than your SLO: SLO 99.9, SLA 99.5.
- Exactly: what is counted, where, by whom, planned work, what the customer gets (mostly credit), and how he asks for it.
- A lawyer reads it. Technology signs that it can be **measured**.

## Different customers

Separate numbers for large customers, or for free and paid. Otherwise, the average hides that one customer has been down for a day: 1 of 2,000 is 0.05%.

## Checked

Checked on 2027-01-01: [making SLOs](https://sre.google/workbook/implementing-slos/), [example of a rule for the budget](https://sre.google/workbook/error-budget-policy/), [alarms on SLOs](https://sre.google/workbook/alerting-on-slos/). "Each nine costs ten times" is a rule of thumb.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
