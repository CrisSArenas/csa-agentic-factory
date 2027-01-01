# Metric loop

Tries one idea, measures it, and keeps it only when the number gets better.

## Use it when

- One number shows success: speed, size, cost, accuracy or test time.
- Measuring takes minutes, not hours.

## Run it

```
factory run metric --metric "node scripts/size.js" --better lower --target 200 --rounds 10 --protect "scripts/*"
```

The command must print the number last.

## One round

1. An agent reads the results so far and makes one new change.
2. The tool checks that no protected file, test or secret rule was broken.
3. It runs the project checks, then measures.
4. Better: save it. Not better: undo it.
5. Write a line in `results.tsv`, also for ideas that failed.

## It stops when

The target is reached, three tries in a row bring nothing, or the limit is reached.

## Good to know

- Protect the files used for measuring with `--protect`. A number that can be changed will be changed.
- If the number moves by itself between runs, measure several times inside your command and print the middle value.
- A tiny gain with a lot of new code is not a win. Look at the changes before you accept.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
