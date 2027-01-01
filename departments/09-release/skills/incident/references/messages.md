# Messages during an incident

## Rules

1. What can people not do, and since when? In their words, and not in ours.
2. What do we know, and what not yet? No guesses about the cause.
3. What should they do now? Also "nothing" is useful.
4. When does the next message come? Keep to it, also without news.
5. Never promise a time for the end, unless you know it.
6. Never blame, neither a person nor a provider.

## For users

**First one**

> Since 10:20, many customers cannot pay. Your cart is kept. Please do not try it several times. We are working on it, and will write again by 11:00.

**In between**

> Paying is still not possible. We have found the part that causes the problem, and are going back to the previous version. Next message by 11:30.

**All-clear**

> Since 10:51, paying works again. Orders that you finished before 10:20 are not affected. If an amount was charged and you did not get a confirmation, you do not have to do anything: we are checking all of them today, and will write to you.

**Later**

> On Tuesday, paying was not possible for 31 minutes. The cause was a wrong setting in a new version. We have repaired it, and added a check which finds this before a release. We are sorry.

## For the owner

```
Level 1, since 10:20. Checkout down for all.
Harm:      about 40 orders each 10 minutes
Doing:     going back to 5.1.3, effect expected at 10:45
Need:      nothing at the moment / decision: ...
Next:      11:00
Lead:      Ana
```

Six lines. If you need a decision, write two options and your proposal.

## In the working place

Each line with the time. Facts, steps, decisions. Guesses are marked:

```
10:24  FACT      errors on /pay 92 %, everything else normal
10:25  GUESS     new version from 10:18?
10:26  DECISION  go back, do not search further  (Ana)
10:31  STEP      5.1.3 is running on 2 of 6
```

This is the later timeline, for free.

## To an outside service

> Since 10:20 UTC, your address `POST /v2/charges` answers our account with 503, about 9 of 10 calls. Identifiers of three calls: ... Before 10:20 none. On our side, nothing was changed in the last 24 hours. What is the state, and until when?

Short, with times in UTC and identifiers, without keys and without customer data.

## When personal data is affected

Then no message goes out without the persons responsible for privacy and law. In many countries there are short periods for reporting. In the European Union it is usually 72 hours for the report to the authority, counted from the moment when you know about it. Write down the time at which you learned it. See `security-incident`.

## Tone

Calm and concrete. "We are sorry" is good, once. "A small number of users" only if you have counted. "Everything is under control" makes people nervous.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
