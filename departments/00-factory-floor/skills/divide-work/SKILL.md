---
name: divide-work
description: "Splits work between several agents or people so that nobody waits for or overwrites anybody: what is really separate, which shared parts are agreed first, who owns which files, how many helpers pay off, and in which order the parts are joined. Use before starting parallel agents, when two helpers keep colliding, when joining takes longer than building, or when asking whether a team is worth it at all."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Divide work

More hands help only if the pieces do not touch each other. Two agents on separate files are twice as quick. Two agents on the same file are slower than one, and one of them loses work. So the real task is not giving out work. It is finding the **seams**, and agreeing on what crosses them, before anybody begins.

## When to use

- At least three tasks that could be separate
- One alone would take too long, or needs very different knowledge
- Two helpers get into each other's way
- "Shall we use five agents?"

Not if the design is still open. One mind until it is clear. How to cut tasks at all: `make-plan`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Looking, drawing, proposing | Starting many agents. They use your plan or credit, all at once |

Only the manager starts others. A helper that starts helpers loses the overview, and your money.

## Steps

### 1. List tasks with their files

Real files, found by looking: who calls this, which tests, which settings, which lists of packages, which migrations?

### 2. Draw what needs what

Tasks with nothing before them can begin. The longest chain decides the time. If it has five links, no number of helpers makes it shorter.

### 3. Find what is shared

| Shared | Solution |
|---|---|
| The same file | One owner. Or a small task before that cuts the file |
| A form: names, types, answers of an API, columns | Agree and write it down **first**. It is a task of its own |
| A list that all extend (routes, translations, migrations, packages) | One person enters all, or each in an own file |
| A test database, a port | Each one their own |
| A decision ("how do we show errors?") | The owner decides now |

### 4. Write the agreement

One page or one file with types: [contracts](references/contracts.md). Each helper gets it. Nobody changes it alone.

### 5. Is it worth it?

| Situation | Helpers |
|---|---|
| Most files are shared | 1 |
| Two or three clear areas | 2 or 3 |
| Many equal, separate things (60 pages, 200 files) | A swarm, 3 to 5 at once |
| The design is open | 1 |
| Joining takes longer than building | Fewer |

Each helper costs: a brief, reading into it, a check, joining. About 20 to 40 minutes of work for it. Below an hour of own work per task, it does not pay.

### 6. Owner by knowledge

Who fits? `AGENTS.md` of the department. Who builds does not approve: plan the review as an own task.

### 7. Plan the joining

Who joins, in which order, what is checked after each part? Shared parts first, then what others need, then the rest. Daily, and not at the end.

### 8. Onto the board

Files and needs written for each task. The tool gives out no task whose files touch those of a running one.

### 9. Begin small

Two first. Do the agreement and the cut hold? Then the others.

## Done when

- Each task has one owner and its own files, without an overlap
- The agreement is written, and each helper has it
- The order of joining is known, with a check after each part
- You can say why it is N helpers, and not one

## Common mistakes

- Beginning before the form is agreed. "We will see."
- "You take the upper half of the file."
- Splitting because it is possible.
- Six helpers, and one person who has to read everything.
- Forgetting files that everybody touches: lock files, lists, translations.

## Files

| Open | When |
|---|---|
| [references/contracts.md](references/contracts.md) | Agreeing on what crosses the seam |
| [references/failures.md](references/failures.md) | Collisions, waiting, parts that do not fit |
| [references/example.md](references/example.md) | Five agents, and why it became three |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
