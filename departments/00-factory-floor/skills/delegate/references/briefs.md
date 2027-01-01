# Briefs, line by line

## Good and bad

| Line | Bad | Good |
|---|---|---|
| Task | "Improve the upload" | "Photos above 10 MB are made smaller in the browser before the upload" |
| Why | (missing) | "Drivers upload with a bad network. Now 30% break off" |
| Read | "The code" | "`web/upload/`, `docs/decisions.md` entry 14" |
| Change | (missing) | "Only `web/upload/**` and its tests. Not the server" |
| Ruled out | (missing) | "The library X: kills old phones, see branch `try-x`" |
| In doubt | (missing) | "If a new package seems needed: stop and ask" |
| Done when | "It works" | "`npm test upload` is green, and a photo of 14 MB arrives with less than 2 MB" |
| Return | "Tell me" | "Changed files, output of the test, sizes of 3 photos, what is open. At most 20 lines" |

## By kind

**Search.** "Find all places that read the price of an order. Return a table: file:line, what it does with it, one sentence. Say also where you did **not** look."

**Build.** All lines. The most important ones: change, done when.

**Review.** The change, the goal, the spec. "Find what is wrong, missing, or dangerous. For each: place, how one sees it, how bad. If you find nothing, say what you have looked at. Do not repair."

**Repair.** How one sees the fault (command), since when, what was ruled out. "First a test that is red. Then the repair."

**Compare.** Criteria and weight **before**. "Table, then one recommendation, and what would change it."

**Write.** For whom, what they should do afterwards, length, example of the tone, facts with sources. "What you do not know, mark it. Do not invent."

## Length

A third of a page to one page. Longer? Then it is several tasks, or the explanation belongs into a file that everybody can read.

## What always belongs in

- Where the truth is, if two things contradict each other
- What may not be touched
- What "ready" is, so that one can run it
- Form of the answer. Without it: three pages of text

## What does not belong in

- Your suspicion, if you want an independent view
- Secrets, personal data
- History: "first we thought, and then ..."
- "Be very careful", "you are an expert". It changes nothing. Say **what** to look at

## Several helpers

Each one gets what the others do, in one line: "Somebody else builds the page. You agree on `contracts/invoice.ts`. Do not change it." Otherwise both build the same thing.

## A complete one, short

```
Task:      The export of customers also contains the field "language".
Why:       Marketing sends the wrong language to 4,000 people.
Read:      src/export/customers.ts, docs/export.md
Change:    src/export/**, docs/export.md. Nothing else.
Agreed:    Column at the END, otherwise the import at the partner breaks. Empty if unknown.
Ruled out: Taking it from the country. Wrong for Switzerland and Belgium.
In doubt:  stop, write the question onto the board.
Done when: npm test export is green, and a line for a customer without a language has an empty last field.
Return:    changed files, output of the test, three example lines with invented names.
```

110 words. Everything that one would otherwise ask is in it, and the most valuable line is "at the END".

## Before sending: three questions

1. What would a lazy helper do with this, and would I accept it?
2. Which sentence could be understood in two ways?
3. How do **I** see in two minutes whether it is right?

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
