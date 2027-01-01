---
name: slo-design
description: "Defines how reliable a service must be from the view of its users, measures it, and turns it into an error budget and alerts that matter. Use for SLI, SLO, SLA, error budget, burn rate, '99.9%', availability targets, too many or useless alerts, arguments between new features and stability, or a contract that promises availability."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# SLO design

Without a goal, each fault is a catastrophe, and each calm week is luck. An SLO is one sentence on which everybody agrees: "Of 1,000 orders, 999 work, and within two seconds." From it follows everything else: how much risk is allowed this month, when somebody is woken up, and when new features wait.

## When to use

- "How reliable do we have to be?"
- Product and operation argue: new things or repair?
- Alarms ring, and nobody looks anymore
- A customer wants a promise in the contract
- For building the measuring: `monitoring-stack`. For the people at night: `on-call`

## Three words

| | Means | For whom |
|---|---|---|
| SLI | The measured number: good events / all events | Technology |
| SLO | The goal for it, over a time | The team and its boss |
| SLA | A promise with money behind it. **Weaker** than the SLO | Customers and lawyers |

## Safety first

Reading and calculating is free. New alarms that wake people, and promises to customers, need a yes of the owner.

## Steps

### 1. What does the user want to do?

Not "the server runs". But: log in, find, buy, get the report by 8:00. Write the three to five ways that matter. Everything else gets no SLO.

### 2. What is good?

For each way, one sentence that a machine can count:

| Kind | Good is |
|---|---|
| Request | Answer without our fault, and within 800 ms |
| Jobs, pipelines | Data are complete, and younger than an hour at 8:00 |
| Storage | What was written can be read again |

Good and **quick** belong together: an answer after 30 seconds is an error. Say what does not count: wrong input of the user (4xx, but not 429), robots, tests.

### 3. Where is it measured?

As near to the user as possible. Load balancer: mostly right, and easy. The program itself: it does not see when it is dead. Plus a test from outside each minute, for quiet services.

### 4. Look at the past

Four weeks. What did you really reach? Nobody can hold a goal that was never reached.

### 5. Choose the goal

Where do users begin to complain? A little above it. And not higher, because each nine costs about ten times as much. Table in [decisions](references/decisions.md). 28 or 30 days, moving.

```
python3 scripts/slo_calc.py --slo 99.9 --days 30 --events 12000000
```

shows what may go wrong, and the numbers for the alarms.

### 6. The budget

100% minus the goal is the error budget. It is there to be **used**: for releases, for tests, for moves. What is not used was perhaps too much caution.

### 7. Agree what happens when it is empty

In writing, signed by product **and** technology, before it happens:

- Under 25% left: risky releases wait, the largest cause goes into the plan
- Empty: only repairs and safety, until it is positive again
- One fault took more than 20%: a review with tasks
- Who may make an exception?

### 8. Alarms by speed

Not "error rate above 1%". But: "at this speed, the budget of the month is gone in two days". Two alarms that wake, one that writes a ticket. Rules in [alerts](references/alerts.md).

### 9. Look at it

Each month, 30 minutes: used how much, by what? Were users unhappy, and the number was green? Then the SLI is wrong. Was it red, and nobody noticed? Then the goal is too strict.

## Done when

- Three to five sentences, understood by somebody from sales
- The number comes by itself, and was compared with real faults of the past
- The rule for an empty budget is signed
- The alarm was tried with an artificial fault

## Common mistakes

- 99.99%, because it sounds good. That are 4 minutes in a month, and one restart is longer.
- An SLO for the processor.
- The average of the answer time.
- 40 SLOs.
- The budget is empty, and nothing happens. Then you have a number and no SLO.
- The same number in the SLA and the SLO.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | How many nines, kinds of SLI, dependencies, quiet services |
| [references/alerts.md](references/alerts.md) | Rules for alarms by speed, with PromQL |
| [references/failures.md](references/failures.md) | The number lies, or nobody cares |
| [references/example.md](references/example.md) | A shop, from 61 alarms to 3 |
| `scripts/slo_calc.py` | Budget, minutes, speeds |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
