---
name: build
description: "Builds a feature in small working steps, each one checked before the next. Use when writing or changing code for an agreed task."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Build

## When to use

- The goal is clear and has a check.
- If you are still guessing what to build, go back to the `spec` skill.

## Steps

1. Run the checks first. Know what was already broken.
2. Read the code around the change and one similar feature. Follow its style.
3. Take the thinnest slice that does something real.
4. Build it with the `test-first` skill when the behavior can be tested.
5. Run the checks. Green means continue, red means stop and fix.
6. Save the step with a clear commit if the owner allows commits.
7. Repeat until the spec is covered.
8. Read the full diff as if someone else wrote it. Delete what is not needed.

## Before each change, ask

- Does this already exist in the project, the language or a library we have?
- Is this the least code that solves it?
- Does every changed line belong to this task?
- What happens with empty, huge, repeated or hostile input?

## Done when

- Every check in the spec passes, and you saw the output.
- The diff contains only this task.
- Someone new could understand it without asking you.

## Common mistakes

- Writing everything first and running it at the end.
- Fixing nearby code nobody asked about. Write it down instead.
- Building options, settings and layers for a future that may never come.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
