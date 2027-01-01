# One timeline

## The table

```
time_utc             | source        | system   | who          | what                                   | sure
2026-05-04T08:14:03Z | entra signin  | -        | k.brandt     | login, 203.0.113.7, device code        | fact
2026-05-04T08:14:40Z | exchange      | mailbox  | k.brandt     | rule "." made                          | fact
2026-05-04T08:20Z    | person        | -        | M. Ruiz      | "saw a strange window"                 | said, ±10 min
```

One line for one event. Keep the original line with its number, so that everybody finds it again.

## Times

| Trap | |
|---|---|
| Time zone | Firewall in local time, cloud in UTC, Excel in something. Convert, and write down from what |
| Summer time | One hour exists twice |
| Clock is wrong | Compare each machine with a good clock, write down the difference. Calculate it, do not change the original |
| Form | `04/05/2026`: 4 May or 5 April? Look at a day above 12 |
| Arrived or happened? | Many central logs show when the line **arrived**. Late lines are in the wrong place |
| Times of files | Can be forged. On NTFS, compare `$STANDARD_INFORMATION` with `$FILE_NAME` |
| Seconds or milliseconds since 1970 | 10 or 13 digits |

## Joining

1. Few sources first: login, administration, program that runs, network
2. Only the window: from two days before the first find
3. Common key: account, address, machine, session
4. Mark the sure events. Hang the others onto them

Tools: Timesketch with Plaso for large ones, otherwise a table or DuckDB over the files.

## Reading

- What is the **first** strange event? And what happened an hour before?
- Where does the same thing happen on two machines within minutes? He moves
- Work hours of the attacker: a pattern shows other days
- **Holes**: a log that has 300 lines each hour, and from 2:00 to 3:00 none

A hole has three possible reasons: nothing ran, the way for logs was broken, somebody deleted it. Which one? Look at a second source for the same hour.

## Theories

Write down at least two. For each one: what would we see if it were true, and what if not? Look for what speaks **against** your favorite. Then the sentence in the report: "The traces fit to A. Against B speaks X. We could not check Y, because the log is missing."

## For the reader

The lead needs ten lines, and not ten thousand:

```
Day 0   08:14  Karin types a code into the real login page. He has her token
Day 3          Jens, the same way
Day 12  02:40  scan-service gives consent for an app. From now on he reads everything
Day 23  07:55  four mails with a false bank account
        08:14  a customer calls
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
