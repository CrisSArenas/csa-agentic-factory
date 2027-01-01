# Review loop

Improves a change until an independent reviewer has no serious problem left.

## Use it when

- Your branch is finished, and you want it checked hard before people look at it.

## Run it

```
factory run review --base main --goal "Customers can download their invoices"
```

## One round

1. The tool runs the checks on your branch.
2. A reviewer who can only read compares the change with the goal.
3. If it does not pass, a builder gets the exact problems and repairs them.
4. A new reviewer looks again, without knowing the earlier opinion.

## It stops when

The review passes, the same problem comes back three times, or the limit is reached.

## Good to know

- Write a clear `--goal`. Without it the reviewer has to guess.
- No clear verdict counts as "not passed".
- This does not replace a human review for changes that cannot be undone.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
