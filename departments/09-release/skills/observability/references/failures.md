# When you see nothing in spite of everything

## The users notice it first

Then a number from the view of the users is missing. Take the last three cases: what would have shown it? Often it is a simple trial from outside: each minute, one robot signs in and searches for something. It finds wrong certificates, wrong addresses and empty pages, which the service itself considers normal.

## Too much noise

See [alerts](alerts.md): two weeks of counting, then clean up. Muting the channel is no solution, because then the one real alert is quiet too. Until it is clean: the three most important ones go to another place.

## A key or a password is in the log

1. Replace it at the provider, now. Logs were read, copied and sent on.
2. Stop the place that writes it.
3. Delete the lines, as far as possible, also in copies.
4. Who had access, and was it used? See `secret-sweep`, `security-incident`.
5. Test: call with an invented secret value, and then look for it in the output.

Usual ways: complete headers, error messages with the address of the database, debug mode, objects that are printed completely.

## The bill explodes

| Cause | Repair |
|---|---|
| Debug is on in production | Off, with an automatic end |
| Each successful request | Keep a share |
| Identifiers as labels | Into the log, and not into the number |
| The same thing three times: log, number, trace | Decide which place answers which question |
| Stored forever | Short by default, longer with a reason |

Ask for each of the largest sources: when did we last use it?

## Numbers contradict each other

One page says 1 percent errors, and another one says 4. Look at the definition: with or without repeats? Measured at the entrance or in the service? Which time range? Write the definition under the picture. One number, one place.

## The trace ends in the middle

Somewhere the id is not passed on: a queue, an old service, an own call without the library. Look for the last part that has it. Until it is repaired, write the identifier of the order in both parts.

## The average looks good

Use p95 and p99, and divide: by version, country, customer, address. In an average, a dead server of ten is only "a little slower".

## Everything was green, and the result was wrong

Technical numbers do not see content. Add checks of the meaning: sum of the day within the usual range, number of invoices equals the number of orders, share of empty results. See `data-quality`. For AI answers, see `output-guardrails`.

## Small program, no money for large systems

Then this is enough: logs as JSON into a file with an end date, one address `/health` that really asks the database, a free check from outside, and a mail when the job does **not** report. Four things, one afternoon.

## Nobody looks at the page

Perhaps it answers no question. Ask the people on duty which three things they look at first. Build this page, and delete the others.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
