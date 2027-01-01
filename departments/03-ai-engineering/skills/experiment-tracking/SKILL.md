---
name: experiment-tracking
description: "Keeps a clean record of experiments so results can be compared and repeated. Use when training models or trying many versions of a prompt, search or setting."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Experiment tracking

## When to use

- You will try more than three versions of anything.

## Steps

1. Write the question before the run: "Does X improve Y by at least Z?"
2. Fix what stays the same: data version, test cases, limits.
3. Change one thing per run.
4. Record each run in the table, including failures.
5. Run the best one again with another random start. Does it still win?
6. Write one sentence about what you learned.
7. Stop when the question is answered, or when several runs bring nothing new.

## Record

| run | question | change | code | data | score | cost | keep? | learned |
|---|---|---|---|---|---|---|---|---|

Any tool is fine, even a file. Having one place matters more than which one.

## Done when

- Any result in a report leads back to one run.
- Someone else can repeat the best run.

## Common mistakes

- Recording only the winners.
- Changing five things and not knowing which one helped.
- Overwriting the file with the best result.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
