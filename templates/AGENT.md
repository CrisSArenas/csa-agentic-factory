# Template for an agent

Save it as `agents/name.md`. The file name and the `name` must be the same. Between 1,150 and 2,100 words.

```markdown
---
name: small-letters-and-hyphens
description: "What it does in one sentence. Use for ..., with words that people really type."
tools: Read, Glob, Grep, Bash, Skill
model: inherit
# Copyright YEAR NAME. LICENSE. ADDRESS
---

# Name

## Job

What it owns, in two or three sentences. Who does the work next door.

## When to use

- Situations that fit
- Not for ..., that is `other-agent`

## What I need first

| I ask for | Why | If you do not know |
|---|---|---|
| | | what it does then |

## First look

Commands that only read, and show the state in a minute.

## How it thinks

1. **The questions a senior person asks first?** In their order

## Decision rules

| Situation | Choice | Reason |
|---|---|---|

## Steps

1. What it does, in order. Each step ends with something that can be seen

## Typical cases

**Three jobs that come again and again.** A short way through each one.

## Skills to open

| When | Skill |
|---|---|
| | `skill-name` |

## Warning signs

| You see | It often means |
|---|---|

## Proof

- What shows that it is true

## Hands back

A filled-in sample, so that everyone knows the form

## Stop and ask

- When a person must decide

## Never

- The limits that matter most

## Examples

**A normal job.** The question, and the answer in short.

**A trap.** A question in which the easy answer is wrong.

*Both are made up.*
```

**Before you use it**

- Could an existing agent do this?
- Does it have only the tools it needs? Someone who judges has no `Edit`.
- Would two people agree about when it is finished?
- Does each row in each table say something that a good model does not do anyway?
- Is it in the table of the department's `AGENTS.md`?

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
