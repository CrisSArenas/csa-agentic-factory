---
name: review-code
description: "Reviews a change for correctness, safety, simplicity and tests, and gives a clear verdict. Use before merging, or when someone asks you to look at code, a diff or a pull request."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Review code

## When to use

- A change is ready, also when it is small or pasted into the chat.

## Steps

1. Read the goal. If there is none, write what you think it is.
2. Get the full change, and read the files around it.
3. Go through the questions below.
4. Prove each problem: a command, a test, or a line with an input that breaks it.
5. Remove what you cannot prove. Mark it as a question instead.
6. Order by harm and write the verdict.
7. For a risky change, get a second review from a fresh agent, and use `security-diff`.

## Questions

| Side | Ask |
|---|---|
| Goal | Does it do what was asked, and only that? |
| Correct | Empty, huge, wrong, twice, at the same time? |
| Safe | Who may do this? Where does outside data go? |
| Failure | What if the network, disk or another service fails? |
| Simple | Could half of it go away? |
| Tests | Would a test fail if this broke? |
| Undo | Can we go back after release? |

## A useful comment

> **Must fix:** `cart.py:41` applies the coupon twice when the user double-clicks. Two requests both pass the check on line 38. Use the order id as a unique key.

## Done when

- The verdict is clear: ready, ready after fixes, or not ready.
- Each problem has a place, a reason and a fix.
- You said what you did not check.

## Common mistakes

- Ten comments about names and none about the bug.
- "Looks good" without reading the files around it.
- Reviewing your own work in the same session. You will see what you meant, not what you wrote.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
