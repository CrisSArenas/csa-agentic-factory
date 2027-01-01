---
name: start
description: "Picks the smallest process that fits a request and opens the right skill, playbook or team. Use at the beginning of any new piece of work, or when it is not clear which skill applies."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Start

This is the front door. It costs one minute and saves hours of doing the wrong thing well.

## When to use

- A new request arrives.
- You are not sure which skill, agent or playbook fits.

## Steps

1. Say the goal back in one sentence.
2. Find the row that fits best in the table below.
3. Open only that skill or playbook. Do not load the rest.
4. Say in one line which path you chose and why, then begin.
5. If the work turns out bigger or smaller than expected, come back here and choose again.

## Which path

| The request | Path |
|---|---|
| A question | Answer it. No process needed. |
| A tiny, clear change | Do it, run the checks, show the result |
| Something is broken | `debugging` |
| The goal is vague | `interview`, then `spec` |
| A clear feature | `spec`, `make-plan`, then `build` |
| Several separate tasks | `divide-work`, then `run-factory` |
| One number must improve | `run-loop` with the metric loop |
| Data has to move or change shape | `data-model`, then `build-pipeline` |
| The product uses an AI model | `model-choice`, then `evals` |
| You are building an agent | `agent-design` |
| "Is this secure?" | `threat-model`, then `security-audit` |
| Test your own running app | `pentest-scope`, always first |
| Look at a change | `review-code` |
| Get it to users | `ship` |

## How much care

| If it goes wrong | Do this |
|---|---|
| Easy to undo | Checks are enough |
| Hard to undo | Checks and an independent review |
| Cannot be undone: lost data, leaked secrets, sent messages, spent money | Checks, two independent reviews and the owner's approval |

## Done when

- One path is chosen and named.
- The first step of that path has started.

## Common mistakes

- Running the full process for a one-line change.
- Skipping the spec because the request "sounds clear" while two readings are still possible.
- Loading many skills just in case. Each one uses up attention.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
