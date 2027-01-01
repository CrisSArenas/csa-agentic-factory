# Example: the first 90 days

*Made up. Prices are made up. The arithmetic is real.*

## 1. The start

A maker of medical parts, 260 people, one cloud, Microsoft 365, two halls with machines. A customer demands "a SIEM". Budget 60,000 a year. IT: 4 people, one of them half for security: Dana.

Offer 1: product, 180 GB a day, 400 rules, 94,000 a year. "You only have to look at it."

Who looks on Saturday? Silence in the room.

## 2. Another question

What shall be found, and how quickly?

| What has happened to similar companies | Found within |
|---|---|
| Mailbox taken over, false bank details | Hours |
| Ransomware | **Minutes to hours**, also at night |
| Key of the cloud stolen | Hours |

Ransomware mostly comes at night and on weekends. So people are needed who look then. With half a person: a service.

## 3. What was built

| | A year |
|---|---|
| EDR on all laptops and servers, **with** a service day and night that may isolate machines | 31,000 |
| Small SIEM in the cloud: logins, mail, cloud, VPN. 6 GB a day | 9,500 |
| Cheap storage with a lock, 12 months, everything else | 2,400 |
| Help for building, once | 11,000 |
| **Sum, first year** | 53,900 |

Each GB was asked for: 180 had been the firewall and the logs of the machines in the halls. Both go into the cheap storage.

## 4. Order

| Week | |
|---|---|
| 1 to 2 | EDR everywhere. 14 machines found that nobody had on the list. One of them: Windows 7, runs a press |
| 3 | Logins, mail. Rules 1 to 4 and 8 |
| 4 to 5 | Each rule triggered on purpose. Rule 3 silent: audit was never switched on |
| 6 | Cloud, VPN. 6 more rules |
| 7 to 8 | Baits: a key, an account, a file. 2 hours of work |
| 9 | Way of an alarm written. Who is called at night? Two people of management too |
| 10 to 12 | Silent, count, repair |

## 5. Counting

| Week 10 | Alarms | Real |
|---|---|---|
| Login from a new country | 61 | 0 |
| Others | 9 | 1 |

61: sales people travel. The rule became points. Only together with a new second factor or a new mailbox rule it rings. Afterwards: 9 a week.

The one real one: somebody tried the account `svc-sqladmin-old`. The bait! It was an employee of a supplier, who found it in an old document and "wanted to see whether it works". Harmless, and a good talk about old documents.

## 6. Day 84, unannounced

A friendly tester, with permission of management, Saturday 22:10: login with a prepared account, mailbox rule, then a harmless program that behaves like ransomware, on a test machine.

| | |
|---|---|
| 22:13 | Login seen, points |
| 22:19 | Mailbox rule: alarm. Service takes it at 22:31 |
| 22:40 | Program starts. EDR stops it, **machine isolated by the service at 22:44** |
| 22:52 | Call to Dana's deputy. Voice box. Then management: answered |
| 23:30 | Account closed |

Good: 4 minutes until isolated. Bad: nobody of IT was reached, and closing the account took 71 minutes, because only Dana knew how.

Repairs: the service may close accounts too, except for five. Two people have tried it. Telephone numbers are checked each month.

## 7. And the customer?

He got: list of sources, 14 rules with date of the last trial, report of day 84 with both bad points, and the times. "That is the first one with something that did not work," he said. And signed.

The demand was "a SIEM". What he wanted was to sleep well.

## What to notice

- "Who looks on Saturday?" turned the plan around.
- 6 GB, and not 180.
- The bait with two hours of work brought the only real hit.
- The bad points of the trial convinced more than a clean report.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
