# Decisions: backups you can trust

## First the two numbers

| | Question to the owner | Bad answer | Good answer |
|---|---|---|---|
| **RPO** | If we must go back, how much work may be lost? | "Nothing" | "5 minutes for orders, 1 day for statistics" |
| **RTO** | How long may it stand still? | "As short as possible" | "2 hours, each further hour costs about 8,000" |

Do it for each database, and not once for the company. "Nothing" has a price. Show it.

## What gives which RPO?

| Method | You lose at most | Helps against a wrong `DELETE`? |
|---|---|---|
| Nightly export | 24 hours | Yes, to last night |
| Base backup plus all logs | Seconds to minutes: the time until a log is copied away | **Yes, to any moment** |
| Snapshot of the disk every hour | 1 hour | Yes, to the hour |
| Asynchronous replica | Seconds | **No** |
| Synchronous replica | Nothing, if a server fails | **No** |
| Delayed replica (1 to 4 hours) | | Yes, if you notice it in time |

So you almost always need two: a replica against broken machines, and logs against broken fingers.

## What gives which RTO?

Calculate it, and then measure it:

```
time = find out and decide + get a machine + copy the base + replay logs + check + switch over
```

Example: 800 GB, and 200 MB per second when copying: 800,000 / 200 = 4,000 s = 67 minutes. Two days of logs, 40 GB each, and 50 MB per second when replaying: 80,000 / 50 = 1,600 s = 27 minutes. Plus 20 minutes to decide, 10 for the machine, 20 to check. Together **2 hours 24 minutes**.

Does the owner want 30 minutes? Then no restore will do. You need a second database that is already running.

## Where do the copies live?

The old rule is still good: **3** copies, on **2** kinds of storage, **1** of them somewhere else. Today we add:

- **1** that cannot be changed or deleted until a fixed date, also not by an administrator
- In **another account** with other people
- Encrypted, with the key in a third place
- **0** errors in the last restore test

## How long?

| Reason | Common time |
|---|---|
| Mistakes that are noticed quickly | 7 to 14 days, to any moment |
| Mistakes found at the end of the month | 5 weeks, one each day |
| Quiet damage, or an attacker who waits | 3 to 6 months, one each week |
| Law and contracts | Ask the legal side. But an archive is not a backup |

These are common starting points, and no rule. Personal data that must be deleted also sits in backups. Write down how long it stays there, and how you prevent a restore from bringing deleted people back: keep a list of deleted ids, and apply it after each restore.

## Which copy: of the files, or of the content?

| | Copy of the files | Export of the content |
|---|---|---|
| Speed for large databases | Good | Slow, and slower still when loading |
| To any moment | Yes, with logs | No |
| Another version or another product | No | **Yes** |
| One single table | Hard | Easy |
| Finds damaged pages | Not by itself | Often, because it reads every row |

Large and important databases use the first, and once a week the second too.

## The restore drill

| Part | How |
|---|---|
| Who | Somebody who did **not** set it up, with the written guide only |
| What | A random database and a random moment, chosen by dice |
| Where | On a separate machine, with the key from the emergency place |
| Check | It starts, five known records are right, the engine's check is clean |
| Write down | Minutes for each part, what was missing in the guide, the new RTO |

A green automatic test each night is good. It does not replace the person who reads the guide for the first time.

## Rights

- The app cannot drop tables.
- People use their own accounts for production, with reading as the normal case.
- The account that **writes** backups cannot delete them.
- Dangerous commands run with a second person, or through a reviewed script.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
