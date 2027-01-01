---
name: build
description: "Builds a clear task in thin working slices: looks at what exists, writes the least code that does it, proves each step, and hands back a change that contains only this task. Use to implement a feature, task or spec, to continue a half-finished change, when a change has grown too large, or when generated code is long, strange or full of things nobody asked for."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Build

Writing code is the easy part today. The difficult part is writing **little** of it, in the right place, in the way of this project, and knowing that it works. A good change looks as if it had always been there. And the person who reads it needs minutes, and not an evening.

## When to use

- The goal is clear and has a check
- Going on with something half finished
- A change has become too large, or strange

Still guessing **what**? `spec`. A fault? `debugging`. Only form, no new behavior? `refactor`. For the traps of a language: its skill in [17 App platforms](https://github.com/CrisSArenas/csa-agentic-factory/tree/main/departments/17-app-platforms).

## Safety first

| Free to do | Needs a yes |
|---|---|
| Code and tests within the task | New packages |
| Trying in your copy | Migrations, login, rights, payment: with a second pair of eyes |
| | Commit, push, merge: as the owner wants it |

## Steps

### 1. The ground

Run the checks **before** the first change. What is red already? Write it down. Otherwise, later it is yours.

### 2. Look first

Read the place that will change, and who calls it. Find **one similar thing** in the project, and do it like there: names, folders, errors, tests. Look whether it already exists: as a function here, in the language, in a package that is there.

### 3. Thinnest slice

Something that really runs, from one end to the other, also if it can do only one case. Then the next case.

### 4. Write it

With `test-first`, where behavior can be tested. At each change ask:

- Is this the least that does it?
- Does each line belong to this task?
- What with empty, huge, twice, hostile, at the same time?
- What if the other side does not answer?

More in [small](references/small.md).

### 5. Run it

After each slice: quick checks. Green: go on. Red: stop, and repair now. Do not write further on red.

### 6. Save the step

One commit for one thought, if the owner allows commits. Message: what, and why.

### 7. Until the spec is covered

Line by line. Also the ugly ones: not allowed, empty, other side is down.

### 8. Try it like a user

Start it, and do it. Green tests say that the parts fit to the tests. `browser-check`.

### 9. Read the complete change

As if somebody else had written it. Delete: outputs, comments that repeat the code, options that nobody uses, things "for later". Mostly 10 to 30% goes away.

### 10. Hand over

What, why, how tried, what not. Everything else that you have noticed: onto the board.

## Done when

- Each check of the spec is green, and you saw the output
- You have done it once by hand
- The difference contains only this task
- Somebody new understands it without asking

## Common mistakes

- Everything written, and run for the first time at the end.
- Repairing something beside the way. Write it down instead.
- An interface with one implementation, a setting with one value, a layer that only passes on.
- A new package for ten lines.
- Comments such as `// increase the counter`.
- "Tests pass", and nobody has opened the page.

## Files

| Open | When |
|---|---|
| [references/small.md](references/small.md) | Keeping code and change small |
| [references/edges.md](references/edges.md) | What one forgets: inputs, others, twice, rights |
| [references/failures.md](references/failures.md) | The change gets large, strange, or is not finished |
| [references/example.md](references/example.md) | 612 lines, and then 48 |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
