# Example: one platform for nine teams

*Made up. The arithmetic is real.*

## 1. The question

Nine teams, 64 services, three ways to run them: virtual machines, a container service, and a cluster that one team built alone. "Let's put everything into Kubernetes."

## 2. Is it right?

| | |
|---|---|
| For it | 64 services, nine teams, each one solves logs, secrets and releases again |
| Against it | Two people know it. Nobody is on call |
| Answer | Yes, **managed**, and with three people for the platform. Without the third one: no |

The third person was the condition. It took four months to find her. In this time, the test cluster was built.

## 3. Size

Measured for two weeks on the old systems, at the busiest hour:

| | Processor | Memory |
|---|---|---|
| Really used by all 64 services | 71 cores | 236 GB |
| Requests, with 2 or 3 copies and some air | 118 cores | 340 GB |
| System parts for each node | about 0.5 core, 2 GB | |

Nodes with 16 cores and 64 GB. Usable on each: 15.5 cores and 62 GB, minus what the system keeps, say 15 and 58.

```
by processor: 118 / 15 = 7.9
by memory:    340 / 58 = 5.9     -> 8 nodes
loss of one zone of three: two zones must carry all: 8 nodes in two zones -> 12 nodes, 4 in each
```

12 nodes: 118 / 180 = 66% by requests. In the busiest hour, autoscaling brings up to 18. That is the upper limit, set on purpose.

Addresses: 18 nodes x 30 pods = 540, double during an upgrade. A /20 for each zone is enough for years.

## 4. The rules, from the first day

Each team gets a namespace for each stage, by a file in git with 12 lines: name, team, size, data class. From it, a template makes: quota, defaults, closed network, rights, alerts to the team's channel.

Five policies. First in reporting mode:

| Policy | Violations in the first week |
|---|---|
| Not as root | 31 services |
| Requests exist | 44 |
| No `latest` | 19 |
| Only our registry | 12 |
| No host paths | 2 |

After six weeks: 0, 0, 0, 0, 1. The last one is the program for logs, with an exception. Then they were set to refuse.

## 5. The order of moving

1. One unimportant service of the platform team itself
2. One real one, of a team that **wanted** it
3. Four more, and the common chart got 11 switches out of it
4. The rest, in groups, at the pace of the teams
5. **Not** moved: the three databases (managed service), and an old Windows program

## 6. The day of tests

| Test | Result | Goal |
|---|---|---|
| Node deleted | 0 errors | 0 |
| Zone closed | 41 errors in 12 s | below 100 |
| Broken release | Stopped after 2 minutes, 0 errors | 0 |
| Empty cluster from git | **9 h 40 min** | 4 h |

Where did the 9 hours go? 5 for secrets that existed only in the cluster, 2 for the certificates (limit of the authority), 1 for a volume that nobody had known. Three tasks. Second try: 3 h 10 min.

## 7. After half a year

| | Before | After |
|---|---|---|
| Ways to run something | 3 | 1, and managed databases |
| A new service until the first release | 9 days | 1 hour |
| Cost each month | 31,000 | 24,500, and after lowering the requests 19,800 |
| Used / requested | 31% | 58% |
| Upgrades | | 2, each in the daytime |

## What to notice

- The answer "yes" had a condition, and the condition was a person.
- The size came from measuring, and the loss of a zone decided it.
- Policies were reports for six weeks before they refused anything.
- "We can build everything from git" was wrong by 9 hours. Now it is true.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
