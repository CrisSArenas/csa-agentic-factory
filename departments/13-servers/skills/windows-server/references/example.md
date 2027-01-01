# Example: each Monday, the drive is slow

*Made up. The arithmetic is real.*

## 1. The complaint

> "On Mondays, drive S: is unusable until ten o'clock. Opening a document takes a minute. Tuesday to Friday it is fine."

The proposal of the supplier: a new storage for 40,000.

## 2. Measure on Monday, 8:40

```
Processor            22%
Available memory     9,300 MB
Disk, sec/Read       0.004
Disk, sec/Write      0.310      <-
Network              180 of 1,000 Mbit/s
```

Reading needs 4 milliseconds. Writing needs 310. So it is not "the disk". Something makes **writing** expensive.

On Tuesday at the same time: 0.006 for writing. The same disk, 50 times faster.

## 3. What is different on Mondays?

| Theory | If true, I would see | Found |
|---|---|---|
| All come back, more users | More open files | 410 on Monday, 395 on Tuesday. No |
| A backup runs | A process that reads all | No |
| Virus scan | `MsMpEng` with much disk | Yes on Sunday, and ready at 4:10 |
| Shadow copies | Writing costs double: the old block is copied first | Each day at 7:00 and 12:00. Also on Tuesday |
| A large file is written again | One program with much writing | **Yes:** `System`, for one share. But whose? |

```powershell
Get-SmbSession | Sort-Object NumOpens -Descending | Select-Object -First 3 ClientComputerName, ClientUserName, NumOpens
```

`PC-0417`, 212 open files, on a Monday. A computer in the archive. On the share lies a folder `Scans`. Each Monday at 8:00, a scanning program reads **all** 190,000 files, and writes a new property into each one. It was installed in February. The complaints began in February.

## 4. Why does it hurt so much?

190,000 files of 2.1 MB each are 399 GB. For each one it changes the first block. Since the shadow copy of 7:00, each first change of a block means: read the old one, write it away, write the new one. So three operations instead of one.

The disk can do about 2,500 operations each second, by contract of the provider. 190,000 x 3 = 570,000, and the program does about 5 such steps for each file: 2,850,000 / 2,500 = 1,140 seconds, if it had the disk alone. With everybody else on it, it was two hours.

## 5. The options

| Option | Cost | Effect |
|---|---|---|
| New storage | 40,000 | It would be twice as fast, and still slow on Mondays |
| No shadow copies | 0 | The users lose "previous versions". They love it |
| Move the scan program to Sunday night | 0 | Good |
| **Only new files** | One setting | 190,000 become about 600 in a week |

The last two, together. The setting was called "incremental", and was off by default.

## 6. Result, three Mondays

| | Before | After |
|---|---|---|
| Time for writing at 8:40 | 310 ms | 5 ms |
| Open a document | 55 s | 1 s |
| Files that the program touches | 190,000 | 580 to 640 |
| Cost | 40,000 (offer) | 0 |

## 7. So that it does not come back

- An alert when writing needs more than 30 ms for 10 minutes, with the five busiest computers in the text
- A question in the form for new programs: "Does it work on a network drive? How many files, how often?"
- The folder `Scans` gets its own volume next month

## What to notice

- "The disk is slow" was half of the truth. Reading and writing apart told the story.
- Comparing Monday with Tuesday was more valuable than any absolute number.
- The beginning of the complaints had a date. It led to the program.
- The offer for 40,000 had been written without one measurement.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
