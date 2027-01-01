# Small steps

Each one: a few minutes, green before, green after.

| Sign | Step |
|---|---|
| One must read a name twice | **Rename** |
| A comment explains a block | Take the block **out as a function**, with the comment as the name |
| A function only passes on | Put it **back in** |
| A long condition | Own name: `const isOverdue = ...` |
| Deep `if` in `if` | Special cases first, then `return` |
| Three parameters that always travel together | Own type |
| Parameter `true, false, true` | Two functions, or a named option |
| Function calculates **and** writes | Calculate apart: this part can then be tested without anything |
| The same five lines, for the third time | Together, if they change for the **same reason** |
| `switch` over a kind, in five places | One table or one type for each kind, with everything that belongs to it |
| File with two subjects | Split |
| Function uses mostly data of another thing | Move it there |
| Global state | Give it in as a parameter |
| `null` is asked for everywhere | Once at the border, then a type without `null` |
| Dead code | Delete. Git remembers |

## In which order?

1. Delete what is not needed. Then there is less to tidy up
2. Names. Then one understands it
3. Take out and split
4. Only now: put together

Whoever puts together first mostly puts the wrong things together.

## Together or not?

Two pieces look alike. Ask: if rule A changes, does B **have** to change too?

| | |
|---|---|
| Yes | Together |
| No, by chance alike | Leave. Three equal lines are cheaper than a wrong connection |
| Do not know | Wait for the third time |

Already wrongly joined? You see it by parameters such as `isInvoice`. Back: copy it into both places, take away in each what it does not need, and look at what is really common.

## Work with the types

Change the type first, and let the compiler show all places. That is the most complete list that exists.

## Messages

`Rename customerNo to customerId (no change in behavior)`. "No change in behavior" is a promise. The reviewer then reads quickly.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
