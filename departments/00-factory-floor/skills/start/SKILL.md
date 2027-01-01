---
name: start
description: "Picks the smallest process that fits a request and opens the right skill, playbook, specialist or team. Use at the beginning of any new piece of work, when it is not clear which skill applies, when a request mixes several things, or when work turned out bigger or smaller than expected."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Start

This is the front door. It costs one minute, and saves hours of doing the wrong thing well. Most requests need **less** process than one believes. Some need much more. The difference is not the size of the work, but what happens if it goes wrong.

## When to use

- A new request arrives
- You are not sure which skill, agent or playbook fits
- The request contains several things at once
- In the middle: it is bigger, smaller, or other than expected

Not needed if the owner already named the skill. Then open it.

## Safety first

Choosing a path is free. The first step of a path may not be: look into "Safety first" of the skill that you open. Three things always go to the owner before you begin: data could be lost, money is spent, something goes to people outside.

## Steps

### 1. Say the goal back

One sentence, in your words: "You want customers to get their invoice as a PDF, without asking support." If you cannot say it, or if two different things would fit: `interview`.

### 2. Is it a question, a change, or a fault?

| | First step |
|---|---|
| A question | Answer it. Look up what can be looked up. No process |
| A fault that hurts people now | `incident`. Strange accounts, stolen data: `security-incident` |
| A fault that can wait | `debugging` |
| A small, clear change | Do it, run the checks, show the result |
| Everything else | Step 3 |

### 3. How bad would a mistake be?

| If it goes wrong | Care |
|---|---|
| Easy to undo | Checks are enough |
| Hard to undo | Checks, and a review by somebody else |
| Cannot be undone: data lost, secrets out, messages sent, money spent | Checks, two independent reviews, and a yes of the owner |

This question decides more than "how many lines?".

### 4. Find the row

The short table is below. The complete one, by subject and platform: [the map](references/map.md).

| The request | Path |
|---|---|
| The goal is vague | `interview`, then `spec` |
| A clear feature | `spec`, `make-plan`, `build` |
| Three or more separate tasks | `divide-work`, `run-factory` |
| One number must get better | `run-loop` with the metric loop |
| "Is this safe?" | `threat-model`, then `security-audit` |
| Look at a change | `review-code` |
| Bring it to users | `ship` |
| A platform is named (Snowflake, Kubernetes, React ...) | The skill for this platform, from the map |

### 5. Open only this one

One skill, and perhaps one file of it. Each opened page takes attention away from the work.

### 6. Say it in one line, and begin

> "This is a clear, small change with a low risk. I do it directly, and run the tests."

So the owner can say at once: "No, this is not small."

### 7. Look again, when something changes

Come back here if: a third file is touched that nobody mentioned, the first check says something else than expected, or after an hour the end is not nearer.

## When a request has several parts

Cut it: "Repair the login, and also make the page nicer, and can we have a report?" Three things, three paths, one order. Say the order, and begin with the one that hurts most. Do not open three skills.

## Done when

- The goal stands in one sentence, and the owner would say yes to it
- One path is chosen and named, with the level of care
- Its first step has begun

## Common mistakes

- The complete process for one changed line.
- No spec, because it "sounds clear", and two readings are possible.
- Opening eight skills, just in case.
- Choosing by the size of the work, and not by the harm of a mistake.
- Staying on the path, although the first step has shown that it is the wrong one.

## Files

| Open | When |
|---|---|
| [references/map.md](references/map.md) | You look for the skill for a subject or platform |
| [references/failures.md](references/failures.md) | Too much process, too little, wrong door |
| [references/example.md](references/example.md) | Seven requests, seven paths |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
