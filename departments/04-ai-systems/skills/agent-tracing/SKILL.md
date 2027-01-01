---
name: agent-tracing
description: "Makes visible what an agent does: one id through all steps, each model and tool call with time, price, versions and result, without secrets, a readable view of one run, a few daily numbers, alarms and limits that stop. Use before an agent runs unattended, when nobody knows why it did something, for rising cost or falling success, loops, or to turn production failures into test cases."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Agent tracing

A normal program does the same thing tomorrow. An agent goes another way each time. So "I cannot repeat it" is the normal case, and the only thing that helps is a record of what really happened: what did it see, what did it decide, what came back? Without it, you argue about guesses. And with it, you find in ten minutes that one tool gives a strange answer.

## When to use

- An agent works while nobody watches
- "Why did it do that?"
- Price rises, success falls, it goes in circles
- Faults from life shall become test cases

Measuring quality: `evals`. Programs in general: `observability`, `distributed-tracing`. Costs: `ai-cost`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Writing along in test | Storing contents of conversations with persons: how long, who reads? |
| | Sending traces to a foreign service |

Secrets and personal things are taken out **before** writing. Afterwards is too late.

## Steps

### 1. Questions first

"What did run X do? What does a success cost? Which tool fails? Did the last release make it worse?" Only record what answers these.

### 2. One id

For each run, passed on to each tool, each helper, each service behind it.

### 3. Each step

Kind, name, parent, begin, duration, tokens, price, success, why it stopped. And the versions: prompt, model (as it stands in the answer), tools. [Fields](references/fields.md).

### 4. Contents

Input and output are needed for understanding, and they are the danger. Cleaned, apart, short time, few readers. Or: all numbers, contents only for 5% plus all failures.

### 5. Result of the run

Success by **code or person**, and not "ended without an error". Plus: finished, stopped by a limit, handed over, broken off.

### 6. One view

A run from top to bottom, indented, long and dear steps visible. Somebody new understands it in five minutes.

### 7. Few numbers each day

Success, price for a success, steps (middle and 95 of 100), time, stopped by limits, refused actions, errors by tool. By version.

### 8. Alarms and brakes

Alarm: price for each hour, success, no runs at all. Brakes are in the code of the agent and stop **immediately**. Alarms come minutes later. [Numbers](references/numbers.md).

### 9. Read

Each week 20 runs: 10 failed, 5 the most expensive, 5 good ones by chance. In the good ones one finds the strange ways.

### 10. Close the circle

Each important failure -> case in `evals`, with its state.

## Done when

- For any run of the last days somebody tells in five minutes what happened
- Price of a success is known, by version
- A limit was reached on purpose: stopped, and visible
- A search for a mail and a key in the traces finds nothing

## Common mistakes

- Everything is stored, forever, with names and keys.
- Only errors are recorded.
- "Success" = no exception.
- Beautiful dashboard, nobody reads runs.
- Helper agents have their own id, without a connection to the parent.

## Files

| Open | When |
|---|---|
| [references/fields.md](references/fields.md) | What is written, cleaning, standard |
| [references/numbers.md](references/numbers.md) | Daily numbers, alarms, brakes |
| [references/failures.md](references/failures.md) | Reading a run, typical pictures |
| [references/example.md](references/example.md) | Success fell from 88 to 71% |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
