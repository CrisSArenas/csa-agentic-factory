# Pipeline failures: sign, cause, repair

| Sign | Cause | Now | So that it stays away |
|---|---|---|---|
| Everything twice since yesterday | Repeated after a break, only appended | Delete the piece, load again | Replace by piece |
| Green, zero rows | File was empty, filter on the wrong date | Load again | Check: rows above N, compared with the same weekday |
| Some rows are missing | Late ones, or refused ones | Last 7 days anew | Table of refused ones, overlap |
| Yesterday is half | Somebody has read while it was writing | | Publish in one step |
| Other numbers after the repeat | `now()` in it, or the source has changed | Use the stored raw data | Date as an input, raw layer |
| A column is empty since Tuesday | Renamed in the source | | Compare the head, share of empty |
| Sum too high | Join multiplies | `data-model`, failures | Rows before = rows after |
| Comes at 9 instead of 7 | Grew slowly, or waits for somebody | | Time for each step as a curve |
| Dies each Monday | Weekend has three days of data, or one giant customer | | Look at the largest pieces |
| "Permission denied" | Key has ended | | Alarm 30 days before |
| Deadlock, source is slow | Asked the main database at noon | | Copy for reading, at night |

## Two runs at the same time

The one of yesterday still runs when today's begins. Allow only **one** at once for each piece (lock, `max_active_runs=1`), and think: may today run if yesterday has failed? For sums over time: no.

## In the morning: a day is missing

1. What is promised to whom, until when? Tell them, **before** they ask
2. Table of runs: which step, which date, first error
3. Cause: source, network, code, data?
4. Repeat only the missing date. It is safe, because it replaces the piece
5. What hangs on it behind? Run those too, in order
6. Compare sum with the source
7. Tell them: ready, and what was different

## Wrong for weeks

First stop it, or put a sign on it: "Numbers since 2 May are wrong". Then repair, then `backfill`. And tell who has decided something with it.

## The source changes without a word

They have their own work. Agree on a contract: columns, kinds, key, time, message before changes. A check at the entrance that stops if it is different. And be kind: they did not know that you exist.

## Nobody knows what it does

1,400 lines of SQL from 2019. Write down what comes in and what goes out. Take one day, and go through it backwards from a number that somebody knows. Then cut it up, step by step, old and new side by side, equal to the cent.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
