# Example: 74 servers in eight months

*Made up. The arithmetic is real.*

## 1. The reason

The contract of the data center ends on 30 September. Today is 1 January. Nine months. To go on would cost 26,000 each month.

So: date first. Beautiful later.

## 2. The list, and the measured truth

| | From memory | Measured for 4 weeks |
|---|---|---|
| Applications | 31 | 38 |
| Servers | 74 | 74 |
| Connections between them | "some" | 211 |
| Partners from outside | 6 | 15 |

Seven applications that nobody had named. One of them: the time clock at the door.

## 3. One way for each

| Way | Applications | Servers |
|---|---|---|
| Switch off | 7 | 15 |
| Buy | 4 (mail, files, tickets, time) | 11 |
| As it is | 14 | 24 |
| Small changes, mostly the database | 11 | 21 |
| Keep | 2 (machine control in the hall) | 3 |
| Build new | 0. **Not now** | 0 |
| **Sum** | 38 | 74 |

The head of development wanted to build the shop new, "if we touch it anyway". Decision of the management: after 30 September. He was not happy. In November he said it was right.

## 4. Groups

From the 211 connections: six groups that talk much inside, and little outside.

| Wave | When | What |
|---|---|---|
| 0 | January to February | Base, line, login. Mail and files bought |
| 1 | March | Two inner tools |
| 2 to 5 | April to July | 22 applications |
| 6 | 9 August | ERP with its database, 4 TB |
| Reserve | August, September | Nothing planned. On purpose |

Counted again: 14 + 11 = 25 applications are moved by ourselves. 2 in wave 1, 22 in waves 2 to 5, and the ERP.

## 5. The ERP

4 TB over the line of 1 Gbit/s at 70%: 4,000,000 MB / 87 MB/s = 46,000 s = **12.8 hours**. Too long for a night. So copied two weeks before, then only changes.

| Trial | Time | Found |
|---|---|---|
| 1 | 9 h 20 min | Index built for 5 h. Now before, and not in the night |
| 2 | 3 h 05 min | Printing of delivery notes goes to an address in the old house |
| 3 | 2 h 40 min | Nothing |

The night: 22:00. Point of return at 1:30. At 0:50, the sums did not fit: 3 cents difference in 11 million. Found in 15 minutes: one invoice was changed at 22:04, when "nobody" worked anymore. The scanner in the warehouse. Copied after. 1:20: go on.

## 6. What happened anyway

- Partner number 15 (a customs office) comes only on Thursdays, and has the old address in its firewall. Changed on Friday. One day without customs papers.
- Reports of the ERP from a tool in the office took 40 s instead of 3: 1,300 questions x 28 ms. The tool moved too.
- The bill of April was 60% above the plan. Sizes one to one. Two months later: 12% below.

## 7. The end

| | |
|---|---|
| Last server off | 11 September |
| Building empty | 24 September, 6 days of reserve |
| Cost each month | 41,000 before, 29,500 after |
| Kept | 3 servers in the hall. They were never in the data center plan, and have an owner now |

## What to notice

- 7 unknown applications and 9 unknown partners were found by measuring.
- 15 servers moved nowhere. They were switched off.
- "Not now" for building new made the date possible.
- Two months of reserve were used for three weeks.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
