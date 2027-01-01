# What goes wrong in a move

## A. What is always forgotten

| Thing | How it is noticed |
|---|---|
| An address in the firewall of a partner | Nightly transfer fails |
| Mail from the program: new address, no SPF | Mails land in spam, and nobody says it |
| Printers, scanners, scales, door systems | Somebody stands in front of it |
| Yearly and quarterly jobs | In January |
| Time zone. The cloud lives in UTC | Jobs run two hours earlier, and reports have another day |
| License bound to hardware | The program does not start |
| Certificates on the old load balancer | After months, when they end |
| Users with an address in their bookmarks or in Excel | They still work in the old system! So make the old one read-only |
| A share with a letter `X:` | |
| Monitoring and backup of the new place | At the first fault |

## B. It is slower

| Cause | Prove |
|---|---|
| The program is in the cloud, its database still in the old house | 400 questions x 12 ms = 4.8 s |
| Disk with a limit | Flat line |
| Smaller processor than on paper | Compare the work, and not the number of cores |
| Names are asked far away | `dig` with times |
| It was already slow | The numbers from before |

## C. It is more expensive

- Sizes were taken over one to one. The old servers were 12% used.
- Everything runs day and night.
- Both places cost at the same time, for longer than planned. Calculate each month: what does a month of delay cost?
- Traffic out, and between the houses.

Two months after each wave, a second appointment: make it smaller. It is part of the move.

## D. Data are not equal

1. Stop. Do not "correct quickly".
2. Number equal, and sum not: rounding, another type, empty and 0.
3. Number not equal: changes during copying, a filter, deleted ones.
4. Special letters: character set. Look at `ß`, `ñ`, `ł`.
5. Dates shifted: time zone.
6. Sorting is different: another collation. Then comparisons and unique keys behave differently too.

## E. The night goes wrong

- The point of return has come, and "only 20 more minutes". **Go back.** You will do it better in two weeks. Almost every catastrophe has this sentence in it.
- Nobody knows the password of the one system. So try all accounts before.
- Three people change something at the same time. One person types, one reads along.

## F. The move is stuck

Signs: 80% for months. What remains are the difficult ones, without an owner, or the people are on other projects.

1. List of the rest: what is missing for each, who must decide?
2. Price of the old house for each month, beside it. To the management.
3. For each: move, switch off, or keep with a signature. No fourth answer.
4. An end date for the **building**, and not for the project.
5. What really cannot move: isolate it, with an owner and a price.

## G. Nobody likes it

The teams were not asked. They got new tools without learning, and now they do everything by ticket. Move one thing **with** each team, and not for it.

## H. Law

Personal data in another country, or with a new supplier: contract for processing, list of sub-suppliers, perhaps an assessment. Before the trial move with real data, and not after. And at the end: a proof that the old place has deleted it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
