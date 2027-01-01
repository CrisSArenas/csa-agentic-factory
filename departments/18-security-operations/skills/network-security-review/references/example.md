# Example: one laptop in accounting

*Made up. All trials with a yes in writing. The arithmetic is real.*

## 1. The question

A bakery with 14 shops and one large hall, 190 computers, 31 servers. A competitor stood still for three weeks after ransomware. The boss: "Could this happen to us?"

What may never happen? "The ovens stop." Then: "We cannot deliver at 4 in the morning."

## 2. The trial

An own laptop, at a desk in accounting, login of a normal person. Two hours, slowly, hall excluded. What answers?

| To | Expected | Real |
|---|---|---|
| Other laptops, file sharing | 0 | **171 of 190** |
| Servers, remote desktop | 0 | 24 of 31 |
| Backup server, administration page | no | **yes** |
| Virtualization, administration page | no | yes |
| Cameras | no | 22 |
| Hall (only looked at the way, not scanned) | no | The way is open |

And without trying it: the password of the local administrator is the same on all laptops (said by IT, when asked).

The sentence for the boss: **"If one person in accounting opens the wrong file, somebody can switch off the ovens and the backup on the same evening."**

Silence. Then: "What does that cost?"

## 3. Ways and cuts

```
laptop -> same password -> all laptops -> one of them belongs to IT -> domain -> backup, virtualization, hall
```

| Cut | Work | Cuts |
|---|---|---|
| Different local passwords (Windows LAPS) | 1 day | Jump over the password |
| Laptops cannot reach each other | 2 days | Jump over the net |
| Backup out of the domain, own login, copy with a lock | 4 days | The end of the company |
| Administration pages only from 3 computers | 3 days | |
| Hall: one way, over a jump computer | 3 weeks | The ovens |

The first three in the first two weeks. 7 days of work.

## 4. Laptops: listening first

Four weeks of flows, laptop to laptop: 1.1 million connections. 99.7% discovery ("who is there?"), which nobody needs. The rest, 3,300:

| | |
|---|---|
| Printer shared over a laptop in shop 7 | A real one |
| Telephone program: calls directly | Allowed, one port |
| Two people share a folder "temp" | File server |
| A laptop in shop 3 asks all others on 445, each night | **?** |

The last one: inventory program of a former supplier. Nobody had known it. Contract ended in 2022, the program went on, and sent its list to him. Off. Talk with the supplier.

Then: rule on, by policy, 10 laptops, 50, all. Complaints: 2.

## 5. Hall

The people of the hall were asked first. The foreman: "On the 1st of the month, the recipe computer fetches the new prices. And when the oven maker calls, we put in the cable." Which cable? A mobile router, in a cupboard. Always switched on, since 2020. Password on it.

Now: jump computer, maker calls, somebody opens it for two hours, recording. The router lies in the boss's office, as a memory.

Cut on a Sunday at noon, when the ovens are cold. Log mode before that, over the 1st. Way back: one switch, tried. Nothing stopped.

## 6. The same trial, four months later

| To | Real |
|---|---|
| Other laptops | 0 of 190 |
| Servers, remote desktop | 0 |
| Backup, virtualization | 0 |
| Cameras | 0 |
| Hall | 0 |
| The bait (an address in each zone) | Rang after 40 seconds |

And then really: in month six, somebody opened the wrong file. In accounting. EDR stopped it, the laptop was replaced. In the flows: 171 tries to reach others. All refused. At 4 in the morning there was bread.

## What to notice

- One sentence, understood by a baker, moved more than 60 pages.
- Three cuts, seven days: and the worst case was gone.
- The foreman knew the router. Nobody had asked him.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
