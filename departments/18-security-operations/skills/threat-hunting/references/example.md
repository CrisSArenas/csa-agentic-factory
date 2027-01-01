# Example: a regular visitor

*Made up. The arithmetic is real.*

## 1. The theory

Hunt number 5, March. Ana (attacks) and Ruben (network, here for 14 years). One and a half days.

> If somebody were inside, his program would ask at home for orders, regularly. I would see: one machine, one address, equal distances, visited by nobody else.

## 2. Visible?

DNS questions with machine: since January. Flows: 90 days. Good. Not visible: laptops at home without VPN. Written down.

## 3. What is normal?

340 servers, 900 laptops, 3 days. 71 million DNS questions. Pairs of machine and name: 1.9 million.

| Step | Remaining pairs |
|---|---|
| All | 1,900,000 |
| More than 50 questions | 212,000 |
| Distances nearly equal (spread below 10%) | 8,400 |
| Name is visited by at most 2 machines | 61 |
| Without the names of our own monitoring | 23 |

## 4. 23 rests

Each one with an explanation **and** proof:

| | Number |
|---|---|
| License servers of special programs | 9. Asked the owners |
| Devices: door system, air conditioning, two printers | 8. Ruben knew them, looked at them anyway |
| A forgotten test of somebody in development | 3. Switched off |
| Own script with a typing error in the name, each 5 minutes since 2023 | 2 |
| `srv-build-07` -> `cdn-metrics.example` each 14 minutes | **1** |

## 5. The last one

Nobody knows the name. Registered 7 weeks ago. Every 14 minutes, spread 20 seconds, 2 KB out, 1 KB in. Since 37 days. On a **build server**.

Ruben: "Perhaps a tool of development?" How would one prove it? Question in the team, without naming the machine: does somebody use a service for metrics with this name? No.

14:40, day one: stop. Nobody logs in to the server. Lead informed, by telephone. Lines saved.

## 6. What it was

(Short, the rest belongs to `security-incident`.) A package for building that somebody had added 37 days ago, with a typing error in its name: one letter. Its install script had brought a small program. It waited for orders. In the logs until then: 3,800 questions, and no order with more than 4 KB.

```
37 days x 24 x 60 / 14 = 3,805
```

This server could read: source code of 6 projects, and the key for **signing** releases. So keys changed, 11 releases of the last 37 days built again on a clean machine and compared. All equal. That took four days, and was the real fear.

## 7. Why had no rule seen it?

- EDR was not on the build servers. "They slow down building"
- New names: no rule
- The install scripts of packages could run: a default

## 8. What came out of it

| Find | Became |
|---|---|
| The query, for servers only | A rule. Rings about twice a month |
| EDR on build servers | 4% slower. Accepted |
| Install scripts off, list of allowed ones | 6 packages need them |
| Key for signing in a module, not as a file | Six weeks |
| The script with the typing error | Repaired. It should have warned about a full disk. Since 2023, it had not |
| Not visible: laptops at home | Task, April |

Time: 1.5 days for two people. If 37 days had been 370?

The hunt of February, by the way, had found nobody. Its page has three tasks, and one of them was: "DNS with the name of the machine". Without it, March would have seen nothing.

## What to notice

- From 1.9 million to 23, in four steps, each one with a reason.
- All 23 were proven, and not only the strange one.
- They stopped at the first strong sign.
- The "useless" hunt of February made this one possible.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
