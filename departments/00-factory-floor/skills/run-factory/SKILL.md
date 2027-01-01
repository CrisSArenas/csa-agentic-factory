---
name: run-factory
description: "Leads several agents through one job from goal to joined, checked result: plan, tasks on the board, the fitting orchestrator, limits, joining, reviews and an honest report, by hand or with the factory tool. Use when at least three tasks are separate, for factory run goal or factory run line, to choose between pipeline, panel, arena, swarm and crew, or when a running job with many agents gets out of hand."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Run factory

You do not build here. You see to it that the right thing is built, by the right ones, in the right order, and that what comes out was really checked. A good manager is mostly busy with three things: **fewer** tasks at the same time, clear briefs, and looking at results with their own eyes.

## When to use

- `divide-work` has found at least three separate tasks
- Goal and checks are clear. If not: `spec`
- Tickets arrive all the time, and shall be worked off
- A job with several agents has got out of hand

For one task with a few steps: no factory. Do it.

## Safety first

| Free to do | Needs a yes of the owner |
|---|---|
| Planning, showing the plan, the board | Starting agents: number, time, money |
| | Merging, releasing, deleting, sending. Never done by the factory itself |

Agents work in copies, on own branches. Nothing gets into your branch by itself. On a computer with real secrets: first `sandbox-setup`.

## Steps

### 1. Take the role

You are the `factory-manager`, and stay in the main session. Only you start others.

### 2. Get the plan

From the `planner`, or with the tool:

```
factory run goal "Customers can download their invoices"
```

It reads the project, puts tasks on the board, and **stops**.

### 3. Look at the plan

Five questions: Does each check of the spec belong to a task? Is the unknown at the front? Do running tasks share files? Is the risk right? What cannot be undone? Show it to the owner in five lines. Wait for a yes, if something costs much or is hard to undo.

### 4. Choose how they work together

| Use | When |
|---|---|
| Pipeline | Each step needs the one before |
| Panel | Independent opinions on one thing |
| Arena | Several solutions compete, and a measure decides |
| Swarm | Many equal, separate things |
| Crew | A long job with a lead and specialists |
| Factory line | Tickets keep coming |

More about each one: [orchestrators](references/orchestrators.md).

### 5. Set limits, start small

```
factory run goal --yes --agents 2 --minutes 60 --budget 10
```

Two or three agents first. Limits for time and money always. After 85% of the budget, no new task begins: the rest is kept for joining and the last review.

### 6. When something comes back

Check by yourself (`delegate`, step 7), board, start what is free now. High risk: in addition a security review and a skeptic.

### 7. After two tasks, look up

Were they what was wanted? If not: stop **all**, and change the plan. Every further hour makes it dearer.

### 8. Join

With the `integrator`, one part after the other, all checks after each one.

### 9. Compare with the goal

Not: "are all tasks green?". But: go through the spec, line by line, on the joined result. `spec-check`.

### 10. Report

```
Goal, reached: yes / partly / no
Built:        what, where (branch)
Proof:        commands and results
Not done:     what, why
You decide:   at most three things
Cost:         time, money, tries
Learned:      one thing
```

## Done when

- Each task is done, dropped or stuck with a reason
- All checks pass on the **joined** result
- The owner has the report, and knows what is open

## Common mistakes

- Starting everything at once.
- Each part green, and nobody has tried the whole.
- Going on, although two results have shown that the plan is wrong.
- Believing reports instead of running checks.
- Hiding in the report what was not reached.

## Files

| Open | When |
|---|---|
| [references/orchestrators.md](references/orchestrators.md) | Choosing and leading one of the six forms |
| [references/failures.md](references/failures.md) | It runs, and something is strange |
| [references/example.md](references/example.md) | One run with the tool, from goal to report |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
