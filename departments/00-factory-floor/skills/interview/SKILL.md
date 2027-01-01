---
name: interview
description: "Asks the few questions that decide the outcome and turns a vague idea into an agreed goal. Use when a request can be read in more than one way, or when a wrong guess would waste real work."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Interview

## When to use

- Two people could read the request and build different things.
- The request names a solution but not the problem.
- Do not use it for facts you can look up in the code or docs. Look them up.

## Steps

1. Read what already exists first: code, docs and earlier decisions.
2. Write down your best guess of the goal and how sure you are.
3. List the open decisions. Put them in order, so that each answer unlocks the next ones.
4. Ask only what can be answered now, at most three questions at once. Give your suggested answer with each one, so "yes" is enough.
5. After each round, update your guess. Drop questions that no longer matter.
6. Ask at least once: "What would make you say this was not worth doing?"
7. End by reading the goal back in the format below, and get a clear yes.

## Read it back like this

```
Goal:          one sentence
For whom:      the real user
Done when:     2 to 5 things we can check
Not included:  what we will leave out
Assumptions:   what we take as true
```

## Done when

- You can predict how the owner would answer the next question.
- The owner said yes to the read-back, including what is left out.

## Common mistakes

- Asking ten questions at once. People answer the first two.
- Asking without a suggestion, which moves your work onto the owner.
- Taking "sounds good" as agreement when nothing specific was said.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
