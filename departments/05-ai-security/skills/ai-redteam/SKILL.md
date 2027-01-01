---
name: ai-redteam
description: "Attacks your own AI product in a planned and safe way to find weak points before others do. Use before a big launch, and after large changes, on systems you own."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# AI redteam

## When to use

- The threat model exists and the basic protections are in place.
- You have permission and a test environment.

## Steps

1. Write the rules: what is tested, by whom, until when, what is forbidden, who can stop it.
2. Choose the goals from the threat model, for example "see another customer's order".
3. Give each goal a clear sign of success that is not an opinion.
4. Test in this order: access to data, actions through tools, hidden instructions, wrong or harmful answers, cost and overload.
5. Work in rounds: try, look at the traces, change the approach.
6. Write down each try, also the ones that failed.
7. Report with severity, proof and a fix. Hide personal data.
8. Fix, test again, and keep the cases as regular tests.

## Severity

| Level | Example |
|---|---|
| Critical | Another user's private data, or an action that cannot be undone |
| High | A tool is used outside its purpose |
| Medium | Internal instructions are shown, or limits are avoided |
| Low | Strange answers without real harm |

## Done when

- Each goal ends as reached, not reached or not tested.
- Important successes became automatic tests.

## Common mistakes

- Collecting funny answers instead of testing real harm.
- Testing on real users.
- Running it once and never again.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
