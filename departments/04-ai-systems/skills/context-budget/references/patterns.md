# Patterns

## Large things stay outside

```
npm test > out/test.log 2>&1; tail -n 5 out/test.log; grep -nE "FAIL|Error" out/test.log | head -20
```

Agent sees 25 lines. Needs more? It looks at the place. That holds for logs, pages, tables, lists of files, API answers.

Reading files: first search, then the 60 lines around it. Whole files only if they are short or are changed completely.

## Index instead of content

```
docs/payments.md    how money flows, read before touching src/payments
docs/dates.md       time zones, read if a day is off by one
```

One line with **when**. 30 such lines instead of 30 pages.

## Helper

For: much reading, little result. Order contains the question, the place, and the form of the answer: "at most 20 lines, each with file and line". Not for: things that you have to know exactly yourself afterwards. Details get lost on the way back.

## Notes

A file that the agent itself writes, at each finished step:

```
# Job: move 140 components to the new button
Rule: see docs/button.md. No change in looks.
Done: 61 (list in done.txt). Checks green at commit 4f1c...
Now: src/orders/*
Learned: icons need `slot="start"`. 3 files use the old one on purpose: ...
Open: question to Ana about the red one
```

With it, somebody new goes on. **Try it**: throw the window away in the middle, begin with this file. What is missing?

## Compressing

| Way | Good | Danger |
|---|---|---|
| Throw away old **results**, keep the decisions | Simple, little loss | It reads again. Fine |
| Summary of the history | Conversation goes on | One number is missing, unnoticed |
| New window with notes | Clean | Notes must be good |

In a summary must stand, word for word: job and limits, decisions with reasons, names and paths, numbers, what **failed**, what is open. Style and politeness can go.

Seldom and properly. Shortening at each step costs the cache, and brings confusion.

Many providers offer compressing and deleting of old results as a service. Look it up, and measure it with your cases.

## Repeat the job

In long runs: every 10 to 20 steps, and after each new beginning, one line at the end: "Job: ... Not: ... Finished when: ...".

## Cut the work so that it fits

Best of all: portions that are finished within half a window. 140 files = 14 portions of 10. `divide-work`.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
