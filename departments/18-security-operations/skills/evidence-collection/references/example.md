# Example: the hour that was missing

*Made up. The arithmetic is real.*

## 1. The state

A web server sends much data to an unknown address. Found Friday, 16:20. Administrator: "I'll restart it, then it will be quiet." Lead: "Please not."

## 2. Collected, in this order

| UTC | What | How | Size |
|---|---|---|---|
| 14:31 | Out of the load balancer, empty security group, protection against deletion | Cloud | |
| 14:38 | Memory and disk | Snapshot of the host | 16 + 80 GB |
| 14:55 | Flow logs, load balancer, CloudTrail, 90 days | Export | 41 GB |
| 15:20 | Central log of the program | Export | 3 GB |

```
$ python3 scripts/evidence_log.py add case-042/ --who "L. Meyer" --source "srv-web-3"
6 files added. Last value: 9f2c...b71e
```

The last value is sent to a second person, and written into the notebook.

Nobody has logged in to the server.

## 3. The memory

A process `kworkerd`, started from `/dev/shm/.x`, file deleted. In the memory it is still there. It sends to `198.51.100.23`. Parent: the web program. So the way in is the web program.

With a restart, this file would never have been seen again.

## 4. The timeline

Three sources: load balancer (UTC), program (local time, without saying so), flow logs (UTC, in windows of 10 minutes).

At first nothing fits: the strange upload is at 03:12, and the process is there since 01:13. The effect before the cause? The program writes in local time: 03:12 = 01:12 UTC. Now it fits:

```
01:12:07  POST /upload  203.0.113.7   file avatar.php.png
01:12:09  GET /uploads/avatar.php.png?c=...   200
01:13     /dev/shm/.x is made and deleted
01:20     first connection to 198.51.100.23
```

## 5. The hole

The log of the program has about 1,100 lines each hour. Between 01:30 and 02:30 UTC: **none**.

| Theory | What a second source would show |
|---|---|
| Nobody came | Load balancer: no requests |
| Log way broken | Other servers have the same hole |
| Somebody deleted them | Load balancer has requests, other servers have lines |

Load balancer: 1,074 requests in this hour to this server. Other servers: normal. So deleted, before the agent had sent them (it sends each 60 minutes! That was the setting).

What happened in this hour? From the load balancer, without contents: 38 requests from `203.0.113.7`, with answers from 2 KB to **214 MB**. The sum: 611 MB.

What has 611 MB? In the memory, in the command history of the process: `pg_dump -t customers`. The table, exported in test: 608 MB.

## 6. The report

| | |
|---|---|
| Fact | Way in: upload that accepted PHP. 4 May, 01:12:07 UTC |
| Fact | 611 MB in 38 answers went to `203.0.113.7` |
| Conclusion | It was the table of customers: size and command fit. 84,000 people |
| Not known | If the attacker had been there before. Logs of the program go back 14 days only |
| Against the conclusion | Nothing found. The content itself was not recorded |

"We cannot prove it, but everything speaks for it" was enough for the lawyer: reported within 72 hours.

## 7. Two months later

The insurance has an expert. First question: "Is this the same snapshot?"

```
$ python3 scripts/evidence_log.py verify case-042/
6 files unchanged. The list is complete. Last value: 9f2c...b71e
```

And the same value is in the notebook of Friday, and in the mail to the second person. The question was done in two minutes.

## 8. What stays

- Logs are sent each 5 seconds, and not each hour
- All programs write UTC with a `Z`
- Logs for 12 months
- Alarm for holes: an hour without a line from a server that normally has 1,100

## What to notice

- The most important file existed only in the memory.
- The effect stood before the cause: two time zones.
- The hole was no lack of evidence. It **was** evidence.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
