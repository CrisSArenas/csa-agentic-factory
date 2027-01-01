---
name: capacity-planning
description: "Finds out how much a system can carry, when it will be full, and what to do before a big day: load model, bottleneck, load tests, headroom, forecasts, autoscaling limits and cost. Use before a launch, sale or season, for 'will it hold 10x?', load testing with k6 or others, sizing servers and databases, growth forecasts, queues and pools, or after the system fell over under load."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Capacity planning

Each system has exactly **one** place that gets full first. Everything else has room. So capacity planning is: find this place, know its number, and know on which day you reach it. Adding machines at another place only makes the line in front of it longer.

## When to use

- A launch, a sale, a season, a large customer
- "Will it hold ten times as much?"
- Something has fallen over under load
- Yearly plan for hardware or money
- For a single slow function: `performance`. For too high cost: `cloud-cost`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Calculating, reading numbers, tests on your own computer | Load tests against any shared or production system. Time, size and an emergency stop are agreed |
| | Load on services of **others** (payment, maps, AI). Almost always forbidden without their permission. Replace them |

A load test against a system that is not yours is an attack.

## Steps

### 1. Describe the load

Not "many users", but: requests each second in the **busiest minute**, by kind, and what one costs.

```
12,000 visitors an hour x 9 pages = 108,000 / 3,600 = 30 a second on average
busiest minute = 3 to 5 times of it -> 120 a second
```

### 2. Measure what there is

Four weeks. For each part: load against how full (processor, memory, connections, disk operations, threads, limits of others). Draw it: is it a straight line?

### 3. Calculate the first limit

For each part: how many requests can it do? The smallest number wins.

```
threads needed = requests a second x seconds for each        (Little's law)
200 a second x 0.25 s = 50 at the same time
```

A pool with 40 is then full, although processor and memory are bored.

### 4. Know the bend

Near full, waiting explodes. A rule for one line: waiting = work x full / (1 - full). At 50%: one time the work. At 80%: four times. At 95%: 19 times. So plan to **60 to 70%** in the busiest minute, and not to 95%.

### 5. Test it

See [load-tests](references/load-tests.md). Like in reality: kinds of requests, data of real size, cold and warm caches, thinking time. Raise it in steps, until it breaks. Write down **what** broke first, and how it breaks.

### 6. Who breaks nicely?

What does it do at 150%? Good: serves 100%, and refuses 50% quickly. Bad: serves nobody. Limits at the entrance, short patience, queues with an end, switch off the unimportant.

### 7. When is it full?

```
python3 scripts/forecast.py usage.csv --limit 500
```

Trend with range, and the day. Then minus the time that you need for enlarging. This is the day of the **decision**.

### 8. Choose

Cheapest first: do less (remember answers, ask once), make it quicker (index), later (queue), larger, more, build it anew.

### 9. For the large day

Written: expected, doubled, and what if three times? Started before, and not by autoscaling. Limits of all providers asked. Changes frozen. Who sits there. A list of what is switched off in which order.

### 10. Afterwards

Expected against real. The next plan is better by this.

## Done when

- The first narrow point has a name and a number, and the second one too
- A test has reached 1.5 to 2 times of the expected load, or has shown why not
- Behavior above the limit is known
- The day of the decision is in the calendar

## Common mistakes

- Testing with 10 rows in the database.
- Each test user waits for the answer before it asks again. Then the test gets slower together with the system, and looks good.
- Averages of an hour.
- Autoscaling as a plan. What is behind does not grow with it.
- Testing once, two years ago.

## Files

| Open | When |
|---|---|
| [references/load-tests.md](references/load-tests.md) | Building, running and reading a test |
| [references/decisions.md](references/decisions.md) | How much air, scaling, numbers to calculate with |
| [references/failures.md](references/failures.md) | How systems fall over, and the way back |
| [references/example.md](references/example.md) | Black Friday with a pool of 20 |
| `scripts/forecast.py` | On which day is it full? Reads a CSV |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
