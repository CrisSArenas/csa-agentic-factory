---
name: handoff
description: "Writes a short note so that a new session or another person can continue without losing anything. Use before ending a session, when the context is getting full, or when changing owner."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Handoff

## When to use

- You stop before the work is finished.
- The conversation is long and early details are getting lost.

## Steps

1. Save the work: commit it on a branch, or list the changed files.
2. Update the board.
3. Write the note in the format below. Keep it under one page.
4. Put facts first. Mark guesses as guesses.
5. Write the very next step so clearly that it can start in one minute.
6. Remove secrets and personal data.

## Format

```
Goal:          what we want, in one sentence
State:         what works now, with the command that shows it
Changed:       files and branch
Next step:     the exact first action
Tried, failed: what not to repeat, and why
Open:          questions and who can answer them
```

## Done when

- Someone who never saw this conversation can continue.
- The next step is one action, not a list.

## Common mistakes

- Telling the story of the session instead of its state.
- Leaving out failed attempts. They are the most expensive part to learn again.
- Writing "tests pass" without the command.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
