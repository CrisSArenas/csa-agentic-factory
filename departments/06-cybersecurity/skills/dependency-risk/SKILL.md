---
name: dependency-risk
description: "Decides if a package is safe to add or keep, and which updates matter. Use before adding a dependency, before a release and after security news."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Dependency risk

## When to use

- Someone wants to add a package.
- The audit command shows a long red list.

## Steps

1. Ask if you need it. Twenty lines of your own code can be the safer choice.
2. Check the exact name and the real source.
3. Look at its health: last release, open security problems, number of maintainers, install scripts.
4. Run the audit tool: `npm audit`, `pip-audit`, `cargo audit`, `govulncheck` or the one for your language.
5. For each serious result find out: do we use that part, and can outside data reach it?
6. Update the reachable ones first, one at a time, with the checks.
7. Write down accepted risks with a reason and an end date.
8. Use the lock file in every build, and fixed versions for build actions.

## Order of work

| Reachable? | Serious? | Do |
|---|---|---|
| Yes | Yes | Now |
| Yes | No | This week |
| No | Yes | Next update, and write the reason |
| No | No | With normal updates |

## Done when

- Each serious result has a decision.
- A clean install from the lock file works.

## Common mistakes

- Forcing all updates until the list is empty and the app is broken.
- Installing a package an AI suggested without checking that it is the real one.
- Looking only at direct packages.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
