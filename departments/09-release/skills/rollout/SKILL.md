---
name: rollout
description: "Releases a risky change step by step, with clear stop signals and a tested way back. Use when a mistake would reach many users, money or data."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Rollout

## When to use

- Large, risky or hard-to-test changes.

## Steps

1. Put the change behind a switch that works without a new release.
2. Choose two or three numbers to watch: errors, speed, and the main thing users do.
3. Write the normal values, and the value that means stop.
4. Try the way back.
5. Go in steps, for example: team, 1%, 10%, 50%, all.
6. Wait long enough at each step to see real use.
7. At a stop value, go back first and ask questions later.
8. Remove the switch when everything is stable.

## Plan

| Step | Who | Wait | Go on if | Stop if |
|---|---|---|---|---|
| 1 | Team | 1 day | No errors | Any lost data |
| 2 | 1% | 1 day | Errors below 0.5% | Above 1% |
| 3 | 10% | 1 day | The same | The same |

## Done when

- Each step was decided by numbers, not by feeling.
- The way back was tried before step one.

## Common mistakes

- Data changes that the old version cannot read. See the `schema-change` skill.
- Looking only at averages. One country or one browser can be broken.
- Old switches that stay forever.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
