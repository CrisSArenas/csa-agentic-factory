# Example: the server called "srv-old-2"

*Made up. The arithmetic is real.*

## 1. What we know

Ubuntu, a version without support since three years. Uptime: 1,104 days. The man who built it left in 2022. A note at the host: "Important! Do not restart!"

The wish: "Move it to a new one. This week."

## 2. Three weeks of looking

Nobody was happy about three weeks. This is what they brought:

| Source | Found |
|---|---|
| `systemctl`, `ps` | A web server, a small database, one Java program |
| Crontabs of all users | 9 jobs. 4 have failed for more than a year |
| `at` and timers | Nothing |
| Connections, each minute for 21 days | 14 partners. 2 of them only on the 1st of the month |
| Files changed in the last 7 days | `/srv/export`, 40 MB each night |
| `/usr/local/bin` | 6 scripts, and 2 of them are used |
| `last` | A user `backup2` logs in each Sunday, from an address in the company |

The Java program is the surprise: it makes the labels for the warehouse. The warehouse did not know that it runs here. "We thought that is in the cloud."

If we had moved it in the first week, 31 people could not have sent a parcel on Monday.

## 3. What moves, and what not?

| Thing | Decision |
|---|---|
| Web server with a wiki | Nobody has written there since 2021. Exported as files, and switched off |
| Database, 2.1 GB | Belongs to the wiki, and to the Java program. Only 180 MB move |
| Java program | Moves. Now with an owner: the warehouse |
| 9 jobs | 2 move, 4 were dead, 3 belonged to the wiki |
| `backup2` | It was a copy to a disk that has been full since 2023. So **there was no backup.** For three years |

## 4. The new one

From code, in git: system, users, unit files, database, the program, two timers. 212 lines. On Wednesday, a colleague builds it with the page and the code, without asking. 26 minutes. He stops twice, and both places were improved.

## 5. Running beside each other

For a week, the new one makes the same labels, and prints nothing. A script compares:

| | Labels | Equal |
|---|---|---|
| Monday | 1,204 | 1,204 |
| Tuesday | 1,187 | **1,179** |
| Wednesday to Friday | 3,655 | 3,655 |

The eight on Tuesday: names with `ß` and `ł`. The old server had another character set. One line in the unit file: `Environment=LANG=C.UTF-8`. And it turns out that on the **old** one, these were wrong for years. The warehouse had corrected them by hand.

## 6. The move

Tuesday, 19:00, after the last parcel. The name `labels.corp.example.com` points to the new one (TTL 300 since Sunday). First label at 19:06.

The old one stays on, and its log is watched: on Wednesday, one scale in the warehouse still asks for the old **address**. Changed at the scale.

On the 1st, the two monthly partners come. One reaches the new one. The other has a firewall with the old address. A telephone call, 15 minutes. Good that we knew his name from the list.

## 7. The end

After 40 days, without any question to the old one: off, and not deleted. After 90 more: deleted, with a yes from the warehouse and accounting.

| | Before | After |
|---|---|---|
| Time to build it again | Impossible | 26 minutes |
| Last good backup | 3 years | Last night, restored once as a test |
| Updates | None for 3 years | Each day, restart each month |
| Owner | "IT" | Warehouse, and a deputy |
| Note | "Do not restart!" | "Restarts each first Tuesday at 6:00" |

## What to notice

- The label on the host was the most honest documentation: it meant "we don't know if it comes back".
- Three weeks of looking prevented one very bad Monday.
- Half of the things did not move at all.
- Running beside each other found a mistake that had been there for years.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
