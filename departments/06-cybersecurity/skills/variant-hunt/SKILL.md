---
name: variant-hunt
description: "Searches for other places with the same mistake after one bug is found. Use after every confirmed security bug and after surprising normal bugs."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Variant hunt

## When to use

- A bug is understood and confirmed.

## Steps

1. Write the cause in one sentence without names from the code: "The id comes from the user, and nobody checks the owner."
2. Write a search that finds the original bug. If it does not find it, the search is wrong.
3. Make the search wider, one step at a time: other names, other functions, other files, other languages.
4. Look at each match and mark it as same problem, safe with a reason, or unsure.
5. Stop widening when most of the matches are noise.
6. Also search without text patterns: the same author, the same copied code, the same kind of feature.
7. Fix them together if you can. Turn the search into an automatic check.

## Record

| Search | Matches | Real | Noise | Next step |
|---|---|---|---|---|

## Done when

- The search finds the original bug.
- Each match has a decision, and what you did not search is written down.

## Common mistakes

- Searching only for the same function name.
- Making the search so wide on day one that nobody reads the results.
- Stopping after the first extra match.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
