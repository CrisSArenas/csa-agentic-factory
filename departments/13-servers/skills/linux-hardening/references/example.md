# Example: one web server, attacked on purpose

*Made up, in a test environment of our own. The arithmetic is real.*

## 1. Before

A server of a shop, reachable from the internet, three years old.

| Question | Answer |
|---|---|
| What is open from outside? | 22, 80, 443, **3306, 8080** |
| Login with a password? | Yes. 14,200 wrong tries yesterday |
| Updates | By hand, the last one 5 months ago |
| The shop runs as | `root` |
| Where can it connect to? | Everywhere |
| Logs | Only here |
| Result of the baseline check | 61% |

The plan of a colleague: "Bring it to 95% in the check." That are 74 settings. We ask something else first: **what would an attacker do?**

## 2. The test before

The security team plays the attacker, with the permission of the owner, on a copy. Assumption: a hole in the shop lets somebody run a command. That can happen to every program.

| Step | Result |
|---|---|
| Who am I? | `root` |
| Read the database password | Yes, in `/opt/shop/.env` |
| Read other customers' backups | Yes, in `/home/deploy/old/` |
| Load a tool from the internet | Yes |
| Stay, with a new timer | Yes |
| Delete the traces | Yes |
| Did somebody notice? | No |

Time: 9 minutes.

## 3. What we changed, in this order

| # | Change | Time |
|---|---|---|
| 1 | Ports 3306 and 8080 closed. Nobody used them from outside | 20 min |
| 2 | Updates, restart, and from now on by themselves | 1 h |
| 3 | Login only with a certificate of 8 hours, through the access by identity. Port 22 closed from outside | 3 h |
| 4 | The shop runs as user `shop`, in a box of level 2 | 4 h, with three tries |
| 5 | Outgoing: only the database, the payment provider and the mail service | 2 h |
| 6 | Logs at once to another machine. 5 alerts | 3 h |
| 7 | Old backups deleted, secrets in the store | 2 h |

20 min + 1 + 3 + 4 + 2 + 3 + 2 hours = 15 h 20 min. Two days.

The three tries of number 4: the shop wrote its cache into its **own program folder**. It now has `/var/cache/shop`. The second: it made small pictures in `/tmp`, and a job of another user collected them there. Now they share a folder on purpose.

## 4. The same attack

| Step | Result |
|---|---|
| Who am I? | `shop`, without any rights |
| Read the database password | Yes, **the one of the shop**. It needs it. But this user can no longer drop tables or read salaries |
| Read backups | No |
| Load a tool | No. The connection was refused, and logged |
| Write a new timer | No. Everything is read-only, except the cache |
| Delete traces | No. The logs are somewhere else |
| Did somebody notice? | After **40 seconds**: "shop tries an unknown address" |

The hole is the same. The effect is another one. That was the goal.

What is still possible: read the data of customers that the shop itself may read. Against that, only repairing the hole helps. It is written in the report, and nobody is in a false calm.

## 5. And the baseline?

After these seven steps: 79%. Then two hours for the cheap points: 88%. For the last 12% there is a list: 9 points with a reason, 5 for the next quarter.

## 6. So that it stays

- Everything is in the code for servers. The next 11 servers were born with it
- Each night: a look from outside, which ports answer? One more than in the list: alert
- The attack as a test, each half year

## What to notice

- 61% and 79% say little. "9 minutes unnoticed" and "40 seconds" say everything.
- The second half of the work is for the case that the first half has failed.
- The outgoing rule stopped the attack, and it was also what told us about it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
