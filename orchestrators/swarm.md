# Swarm

Many similar tasks are done at the same time by equal workers.

```
list of tasks -> worker 1, worker 2, worker 3 -> check each -> join
```

## Use it when

- There are many separate tasks of the same kind
- No two tasks change the same file
- A machine can check each result

## Say this to begin

```
Use the swarm orchestrator. Make the list with a command, and show me the number: WHAT IS ON IT.
Do the first one yourself and write down exactly how. Then one worker, then at most four.
Check each result with COMMAND. At the end compare the list with the results: nothing may be missing.
```

## How to run it

1. Make the full list with a command, not from memory.
2. Do one task yourself. Write down exactly how.
3. Try it with one worker. Improve the instructions until the result is right.
4. Start three to five workers. Each one takes a task from the board.
5. Check every result automatically, and look at a few by hand.
6. Join in small groups and run the checks after each group.
7. Compare the list with the results. Nothing may be missing.

## With the tool

One task for each thing on the list, made by a small script:

```
for name in orders customers articles; do
  python .factory/factory.py board add "Move $name page" --agent frontend-builder --files "src/$name/**" --check "npm test $name"
done
python .factory/factory.py run line --agents 4 --minutes 90
```

In PowerShell:

```
foreach ($name in "orders", "customers", "articles") {
  python .factory/factory.py board add "Move $name page" --agent frontend-builder --files "src/$name/**" --check "npm test $name"
}
```

## Good uses

| Task | How many | Check for each |
|---|---|---|
| Move screens to a new component | 40 | Test, and a picture before and after |
| Review units in a security audit | 60 | Each file is named as read |
| Translate help pages | 120 | All links work, no sentence is missing |
| Add types to old files | 200 | The type check |

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| The same mistake 20 times | Many workers before one result was right | Stop all. Improve the instructions with **one** |
| Conflicts when joining | A shared file, such as a list of routes | Change it first or last, with one owner |
| 58 of 60 came back | Nobody compared | The list at the end is part of the work |
| The results look different | The instructions left room | One finished example says more than ten rules |
| You read for two days | Five workers are quicker than you | Smaller groups, better automatic checks |

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
