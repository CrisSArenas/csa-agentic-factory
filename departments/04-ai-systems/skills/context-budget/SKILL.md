---
name: context-budget
description: "Keeps what an agent reads small and useful: measures what fills the window, cuts what is always loaded, keeps large results outside, loads knowledge when needed, and continues long work with notes instead of a full window. Use when an agent forgets rules, mixes up files, gets worse in long sessions, costs rise with each step, tool lists are huge, or work must go on beyond one window."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Context budget

The window is the desk, and not the archive. A large desk does not help if 200 sheets lie on it: the important one is in there, and nobody finds it. Models become worse long **before** the window is full, because everything in it asks for attention. So the question is not: does it fit? It is: what does the next step need, and what only disturbs?

## When to use

- Forgets rules, mixes things up, repeats itself
- Good at the beginning, bad after an hour
- Each step costs more than the one before
- 15,000 tokens before anybody has said a word
- Work that takes longer than a window

Between people or sessions: `handoff`. Lasting facts: `agent-memory`. Price: `ai-cost`.

## Safety first

Measuring and shortening is free. Before you take away a rule: why is it there? Rules for safety stay, also if they were not "used". Summaries lose things: keep the original, outside.

## Steps

### 1. Measure

What is in there at the **first** step, what at the 30th? By parts: instructions, tools, skills, memory, history, results. [Measuring](references/measure.md).

### 2. What is always there?

Each line of it is paid at each step. Ask for each: would it go wrong without it? Most rule files shrink to a third.

### 3. Tools

Not used in the last 50 runs: away. Above some thousand tokens: load by need.

### 4. Results small

The largest part, nearly always. Shorter at the source (`tool-design`), long ones into a file: "4,812 lines in `out/test.log`, 3 errors: ...".

### 5. Load when needed

Index instead of content. A line says when one opens it. Skills, wiki, files. [Loading](references/patterns.md).

### 6. Side work apart

Searching through 60 files: a helper reads them, and gives back 20 lines with places. Its window is thrown away.

### 7. Order

Fixed at the top, changing at the bottom. What counts now, right at the end: the job, repeated in one sentence.

### 8. Full?

Before it is full, at about 60 to 70%: write notes, begin anew with them. [Notes](references/patterns.md).

### 9. Does it still work?

The same cases with less. Equal or better: keep it. Worse: what was missing?

### 10. Keep an eye on it

Tokens at the first step as a number in the pipeline. It only grows, if nobody looks.

## Done when

- A table shows the parts, before and after
- Cases are as good as before or better, with less
- Long work survives a new window, tried in the middle
- No single result takes more than about a tenth of the window

## Common mistakes

- "We have a million tokens, all in."
- Whole logs, whole files, whole pages.
- 40 installed skills, each with a long description.
- Summarized so much that the one number is missing.
- Cutting in the history at each step: destroys the cache.

## Files

| Open | When |
|---|---|
| [references/measure.md](references/measure.md) | Where the tokens are |
| [references/patterns.md](references/patterns.md) | Files, helpers, notes, compressing |
| [references/failures.md](references/failures.md) | Forgets, mixes up, lost in the summary |
| [references/example.md](references/example.md) | Moving 140 files |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
