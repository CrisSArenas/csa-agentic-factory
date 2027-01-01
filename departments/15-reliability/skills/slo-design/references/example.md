# Example: from 61 alarms to 3

*Made up. The arithmetic is real.*

## 1. The start

A shop, 12 million requests a month, 9 services, 61 alarms. In the last 90 days, the phone rang 214 times at night. Two people have left the on-call group.

And the largest fault of the year (payment failed for 2 hours 10 min) came from a **customer**, by telephone. All 61 were silent.

## 2. What did the 214 bring?

| | |
|---|---|
| "Processor above 80%" | 96, nothing done |
| "Pod restarted" | 51, nothing done |
| "Disk 85%" | 22, something done on the next day |
| "Error rate above 1%" for two minutes | 31, gone before anybody was awake |
| Real faults | 14 |

14 / 214 = 6.5%. Whoever is woken 15 times for one real case stops hurrying.

## 3. Three ways

With the product manager, one hour:

| Way | Good is | Goal |
|---|---|---|
| Find and look | No 5xx, under 1 s | 99.5% |
| **Order and pay** | Order is stored, or the card was honestly refused, under 3 s | 99.9% |
| Delivery note in the warehouse | Printed within 5 min | 99% |

The second one cannot be seen in the HTTP code: the payment provider answered 200, with `"status":"error"` inside. That is why everything was silent. So the program counts `orders_total{result="ok|declined|failed"}`.

## 4. The past

| Way | Last 30 days | Goal |
|---|---|---|
| Find | 99.71% | 99.5% ok |
| Order | 99.82% | 99.9% **missed** |
| Delivery note | 99.95% | 99% ok |

## 5. The budget

Orders: 400,000 attempts a month.

```
$ python3 scripts/slo_calc.py --slo 99.9 --days 30 --events 400000
budget    0.1% = 43 min 12 s of complete outage, or 400 events
```

0.18% failed = 720. So 320 above the budget.

Where are the 720? One evening with the payment provider: 410. Releases: 190, always the first 40 seconds. The rest: 120.

## 6. The rule

One page, signed by both:

> Below 25%: no release of the order way without a second person and a step-by-step release.
> Empty: only repairs for this way. The other ways go on.
> Exception: both together, in writing, with a reason.

It is empty. So the next two weeks: releases without the 40 seconds (readiness and clean end), and if the payment provider does not answer, a second one.

The product manager did not like it. But it was her own signature, and she saw the 720.

## 7. Three alarms

| | | |
|---|---|---|
| Orders, fast | 14.4 for 1 h and 5 min | wakes |
| Orders, slow, and the two others | 6 for 6 h and 30 min | wakes until 22:00, then in the morning for the two others |
| All, slow | 1 for 3 days | ticket |

Two weeks beside the old ones, silent. The new ones rang twice, both real. The old ones 33 times.

Artificial fault in the test system: provider off. Phone rings after 3 minutes.

## 8. After three months

| | Before, 90 days | After, 90 days |
|---|---|---|
| Woken at night | 214 | 5 |
| Of these real | 14 | 5 |
| Orders good | 99.82% | 99.94% |
| Found by customers first | 4 | 0 |

The alarms about disks did not disappear. "Full in less than 3 days" writes a ticket now.

## What to notice

- The worst fault was invisible, because "200" was believed.
- The budget was empty on the first day. This made the plan for the next two weeks.
- Fewer alarms found **more** faults.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
