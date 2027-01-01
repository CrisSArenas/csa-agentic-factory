# When the restore itself goes wrong

## A. The backup cannot be used

| Sign | Cause | What now |
|---|---|---|
| The file is there, and has 0 or very few bytes | The backup job failed, and said "success" | Take the one before. Then an alert for the size |
| "Unsupported version", or it does not start | Another major version | Install the version that wrote it, and upgrade later |
| The key or password is missing | The key was only on the lost server | Ask everyone who ever had it. Without it, the backup is lost. From now on: the key in a second place, and a test with the key from there |
| A log file in the middle is missing | It was deleted too early, or never copied | You can only go to the moment **before** the gap. Say it at once |
| Extensions or collations are missing | The new server is not the same | Keep a list of them beside the backup. Changed sorting of the operating system can make text indexes wrong: rebuild these |
| The restore of one table fails, because of foreign keys | Parent rows are missing | Restore all tables to the side, and copy in the right order |

## B. It takes too long

- **Measure:** how many GB in the first 10 minutes? Calculate the rest, and tell people a time with a reserve.
- Replaying logs is often slower than copying the base. With one base backup a week, you replay up to seven days. A daily one makes it shorter.
- Is part of the data enough to work again? Restore the important tables first, and the archive tomorrow. Plan that before, as a list.
- Indexes at the end: load the data, open it for the most important work, build the rest.

## C. Wrong moment

| Sign | What to do |
|---|---|
| The mistake is in the restored data | You stopped too late. Start again with an earlier target. That is why you restore beside |
| Some minutes of good work are missing | You stopped too early. In PostgreSQL with `pause`, go a little further. Otherwise, start again |
| The time is off by one or two hours | Time zone. Logs in UTC, and the person in local time. Always write the zone |

## D. Damaged pages

Signs: `invalid page in block` (PostgreSQL), `Database page corruption` (InnoDB), errors 823 to 825 (SQL Server).

1. **Stop, and copy the files,** while the server is down. All tries happen on a copy.
2. Is it only an **index**? Then build it again. Nothing is lost.
3. Is a healthy replica there? Switch to it. Physical damage is mostly not copied. But check it first.
4. Otherwise restore, and add the logs until now. Logs usually do not contain the damage.
5. Only if there is no backup: save what can be read.
   - PostgreSQL: export table by table, and leave out the damaged ranges.
   - InnoDB: `innodb_force_recovery` from 1 upwards, one step at a time, only to export. From 4 on, it can damage the data for good.
   - SQL Server: `REPAIR_ALLOW_DATA_LOSS` on a copy. Then look at what is missing.
6. **Find the cause** before you trust this machine again: disk, controller, memory, a file copied while the server was running.

Damage is often weeks old when somebody finds it. Then it is in all newer backups too. That is the reason for regular checks.

## E. Ransomware, or a stolen account

- Do not restore into the same network. The attacker is perhaps still inside. Call the people for security: `security-incident`.
- Change nothing on the affected machines, except taking them off the network. They are evidence.
- Which backup is older than the **break-in**, and not only older than the encryption? That can be weeks.
- Build clean machines, new passwords and new keys. Then restore, check, and only then connect.
- Look at who could delete backups. Copies that nobody can change or delete for a fixed time are the only real protection here.

## F. Everything is back, and something is strange

| Sign | Cause | Repair |
|---|---|---|
| "Duplicate key" when adding new rows | The counter is behind the highest id | Set the sequence or `AUTO_INCREMENT` to the maximum |
| Customers get old mails again | Jobs ran on the restored server | Switch off jobs **before** the start. Tell the customers |
| Search and reports show other numbers | They were not restored to the same moment | Fill them again from the database |
| Files and rows do not fit together | The files live in other storage, with their own backup | Compare both lists. Plan the same moment for both |
| A payment exists at the bank, and not here | It happened after the chosen moment | A list from the other system, and enter it by hand |
| Replicas do not follow anymore | A new history began | Build them again |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
