---
name: multi-agent-design
description: "Decides whether several agents beat one, and designs the team: a reason, a pattern, roles with own tools and limits, handovers as data, state outside, one place that decides, independent checks, failure of a member and a shared budget. Use when work can be split, a fresh check is needed, one window is too small, agents talk in circles or overwrite each other, or somebody wants a swarm."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Multi agent design

Several agents are like several colleagues: they help if the work can be divided, and they cost agreements. Each handover loses knowledge, each parallel one can decide differently, and the bill multiplies. So the first rule: **one good agent first.** And the second: a reason that one can name. "Like a real company, with boss, developer, tester" is no reason, it is a picture.

## When to use

- Work consists of many independent parts
- Somebody must check who does not know the way
- One window is not enough
- An existing team goes in circles, doubles work, contradicts itself

One agent: `agent-design`. Patterns in depth: [ORCHESTRATION.md](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/ORCHESTRATION.md). Running a team in this framework: `run-factory`. Cutting work: `divide-work`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Trying with test data and a small budget | More than about 10 agents, or noticeable costs |
| | Members that change something real |

An attack on one member goes on through its result. Each one checks what it gets.

## Steps

### 1. Measure one

Result, price, time on cases. This is what the team must beat.

### 2. Name the reason

| Reason | Shows itself in |
|---|---|
| Time | Parts that need nothing of each other |
| Independence | Checker who sees only result and order |
| Window | Much reading, short answer |
| Rights | One reads foreign text, another one may act |

None of them? One agent.

### 3. Smallest pattern

Helper -> side by side -> one divides, several work -> stages. In this order. [Patterns](references/patterns.md).

### 4. Roles

Job, tools, rights, limit, form of the answer, for each. Not character and biography.

### 5. Brief and handover

As data with fixed fields. The brief contains everything, because the other one knows nothing. [Handover](references/handover.md).

### 6. One decides

What can be understood in two ways is decided **before** dividing. Names, form, style. Otherwise four parts do not fit together.

### 7. State outside

Board or table: task, owner, state, result. Nobody remembers it in the conversation.

### 8. If one fails

Late, wrong, silent, twice. What then, for each? Each member must be able to be started anew without loss.

### 9. One budget

For all together, steps, money, time, and number of helpers. Helpers start no helpers.

### 10. Compare

Team against one: quality, price, time. Not clearly better: back to one.

## Done when

- The reason stands there, and the comparison has a number
- Somebody killed a member, and the work went on
- No two write to the same place
- Shared limit was reached once, and stopped all

## Common mistakes

- Five roles for a job that one does in ten minutes.
- "Discuss until you agree."
- The checker gets the whole reasoning of the builder. And agrees.
- Each one may change everything.
- Result "looks good", without proof.

## Files

| Open | When |
|---|---|
| [references/patterns.md](references/patterns.md) | Which form, and its price |
| [references/handover.md](references/handover.md) | Brief, result, state, putting together |
| [references/failures.md](references/failures.md) | Circles, contradictions, costs |
| [references/example.md](references/example.md) | Reading 380 contracts |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
