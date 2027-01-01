# When it does not get faster

## The numbers jump around

Something else is running, the machine throttles because of heat, or a neighbor in the cloud takes power. Do this: measure old and new alternately and not one after the other, more runs, compare the smallest values too. If the range stays larger than the gain, the change has no value that anybody would notice.

## Much work, no gain

You have improved a part that nobody was waiting for. Typical: two things run side by side, and you shortened the shorter one. Draw the time as a line: what is the last thing to finish? Only this way counts.

## Only slow in production

| Difference | Look |
|---|---|
| Amount of data | Number of rows, and a few customers with very much |
| At the same time | Locks, queues, connections |
| Distance | Each call over the network costs time |
| Age | Full tables, old statistics, memory that grows |
| Other settings | Debug mode, small pool, less memory |

Measure there, but only by watching: traces with a small share of the requests, no experiments. See `distributed-tracing`.

## Only slow for some

The average looks good, and one customer is angry. Group by customer, country, device and version. Often it is one with a hundred times more data. This one is your test case.

## Slower each week

Something grows: a table without an index, a list without an end, memory that nobody gives back. Draw time and amount in one picture. Does the time grow faster than the amount? Then look for a loop inside a loop.

## The cache shows wrong data

Switch it off first, and then look. Was it data of other people? Then it is a security incident and not a performance problem: keep logs, inform the owner, see `security-incident`. After that, look at the key: what was missing in it?

## Faster, but wrong

Side by side changed the order, rounding is different, one page is missing. That is why you compare results, and not only times. Take it back, write a test for the case, then again.

## The goal cannot be reached

Say so with numbers: "The outside service alone needs 800 ms, the goal is 500." Then there are only other ways: do it in advance, do it later and show something in between, another provider, or another goal. This is a decision of the owner.

It also counts how it feels. A page that shows something after 0.3 seconds and is complete after 2 feels faster than one that is empty for 1.5 seconds. But never show false progress.

## Load test breaks something

Stop at once, that is why there is a stop button. Note the value at which it broke: this is a useful result. Check if anything real was touched: mails, payments, other systems. Before the next try: slower increase and a lower end.

## Everybody wants to rewrite it

"In another language it would be ten times faster." Ask for the table of parts. If 80 percent is waiting for the database, a new language saves at most the other 20 percent.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
