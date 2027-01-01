# Alerts that somebody takes seriously

## The question before each alert

> If this rings at three o'clock at night: what does the person do **now**?

| Answer | Then |
|---|---|
| A concrete step | Alert that wakes |
| "Look at it tomorrow" | Task in the list |
| "Interesting" | Picture on the page |
| "Nothing" | Delete it |

## Ring for the harm, and not for the cause

| Cause (rather not) | Harm (yes) |
|---|---|
| Processor at 90 percent | Answers take longer than 2 seconds for 5 percent |
| One of six servers is gone | Errors above 1 percent |
| Queue has 5,000 entries | The oldest entry waits for more than 10 minutes |
| Database has a lock | Payments are failing |

Exception: things that surely become a failure. Disk full in 24 hours. Certificate ends in 14 days. These are tasks for the day.

## Things that do not happen

Errors only ring when something is there. So also ask about what is **missing**:

- Last successful run of the job older than 26 hours
- No orders for 20 minutes, in a time in which there are always some
- No logs from a service for 5 minutes
- Number of lines in the import under half of the usual

## Thresholds

1. Look at four normal weeks. Where does the curve end up on normal days?
2. Set the limit above that, and add a time: "for 10 minutes".
3. Percentages **and** a smallest amount: 1 error of 2 requests is 50 percent, and no failure.
4. Two speeds: much harm rings quickly, little harm rings slowly.

Better than fixed limits is a goal with an error budget, see `slo-design`.

## The form

```
[2] Payments failing: 6.2 % for 10 min (normal: 0.4 %)
Since:       10:20 UTC, release 5.2.0 at 10:18
Affected:    all countries
First step:  take back the release: <link to the instruction>
Page:        <link>      Who is on duty: ...
```

If you read it on the phone, half asleep, you have to know what to do. The title says what is broken for whom, and not the name of the rule.

## First step

For each alert a short page: what does it mean, how do I check if it is real, what do I do first, whom do I call, what must I **not** do? Ten lines. After each alert it is improved.

## Too many

Write down for two weeks: each alert, and what was done then. Usually a few make most of the noise. For each of the worst ten: delete, join, a longer time, or repair the cause.

| Sign | Healthy |
|---|---|
| Woken at night, for each person | at most once or twice a week |
| Alerts with a real action | nearly all |
| Alerts nobody has looked at for 30 days | 0 |

These values come from experience, and are no standard.

## Who watches the watcher?

If the alarm system is down, it is quiet. An outside place gets a sign of life each minute, and rings if it stays away. And try the whole way once a month: from the made failure to the ringing phone.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
