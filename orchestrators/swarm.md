# Swarm

Many similar tasks are done at the same time by equal workers.

```
list of tasks -> worker 1, worker 2, worker 3 -> check each -> join
```

## Use it when

- There are many separate tasks of the same kind.
- No two tasks change the same file.

## How to run it

1. Make the full list with a command, not from memory.
2. Do one task yourself. Write down exactly how.
3. Try it with one worker. Improve the instructions until the result is right.
4. Start three to five workers. Each one takes a task from the board.
5. Check every result automatically, and look at a few by hand.
6. Join in small groups and run the checks after each group.
7. Compare the list with the results. Nothing may be missing.

## With the tool

```
factory board add "Move orders page" --agent frontend-builder --files "src/orders/**" --check "npm test orders"
factory run line --agents 4
```

## Example

Moving 40 screens to a new component, or reviewing 60 units in a security audit.

## Watch out

- Starting 20 workers with unclear instructions. You get 20 copies of one mistake.
- A shared file that everyone must change. Change it first, or last, with one owner.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
