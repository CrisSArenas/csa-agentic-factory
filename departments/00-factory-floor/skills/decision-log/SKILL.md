---
name: decision-log
description: "Records important decisions with the reason and the options that were turned down. Use when a choice is hard to undo, surprising, or likely to be questioned later."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Decision log

## When to use

- The choice would be costly to change.
- A new person would ask "why on earth is it like this?"
- Skip it for choices that the code already explains.

## Steps

1. Write the decision in one sentence, in the present tense: "We store dates in UTC."
2. Write the reason and the facts it depends on.
3. Name the options that lost, with one honest line for each.
4. Write what would make you change your mind.
5. Save it: `factory board decide "..." --why "..."`, or add it to `decisions.md`.
6. When a decision changes, add a new entry that names the old one. Never rewrite history.

## Example

> **2026-03-02: Uploads go straight to storage, not through our server.**
> **Why:** files are up to 2 GB and our server times out after 30 seconds.
> **Not chosen:** bigger server (only moves the limit), a queue (users wait longer).
> **Look again if:** we must scan files before they are stored.

## Done when

- The reason would still make sense in a year.
- The lost options are there.

## Common mistakes

- Logging everything, so that nobody reads it.
- Writing only what was chosen and not why.
- Changing an old entry after the fact.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
