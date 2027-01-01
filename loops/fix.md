# Fix loop

Repairs the project until all checks are green.

## Use it when

- Tests, types or the build are red, and the checks themselves are right.

## Run it

```
factory run fix --rounds 5 --minutes 30
```

Your checks come from `.factory/config.json`:

```json
{ "checks": ["npm run lint", "npm test"] }
```

## One round

1. The tool runs the checks and takes the first failure.
2. The `debugger` agent receives the real output and looks for the cause.
3. The tool runs the checks again.

## It stops when

Everything is green, the same failure appears three times, or the limit is reached.

## Good to know

- Skipping or deleting a test does not count. The loop sees it.
- If it is stuck, read the last failure yourself. Often the test is right, and the goal is unclear.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
