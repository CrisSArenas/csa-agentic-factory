---
name: variant-hunt
description: "Takes one confirmed bug or hole and finds its siblings: the cause in one sentence, a search that first finds the original, widened step by step, every match judged, all repaired at a shared place, and a check that keeps it from coming back. Use after a vulnerability, incident, pentest finding or nasty bug is understood, when the same mistake keeps returning, or after a library or pattern turned out to be unsafe."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Variant hunt

A mistake is seldom alone. Somebody did not know something, and they wrote more than one place. Or others copied it. Who finds a hole, repairs it and closes the ticket leaves the others for the next one who is searching. And this person now knows **what** to look for, because the repair shows it. So after each serious find: how does this kind of mistake look in general, and where else is it?

## When to use

- Hole, incident, pentest find is understood
- A nasty fault in general, that has done harm
- "We have repaired that three times already"
- A function, library, setting has turned out to be dangerous

Is the cause not known yet: `debugging`. Proving the repair: `prove-patch`. Searching without a starting point: `security-audit`.

## Safety first

Searching and reading is free. Results are a list of open holes: keep it confidential. Trying out only in your own environment, harmlessly. Changing many places is an own change, with tests.

## Steps

### 1. Cause in one sentence

Without names from the code. "An id comes from outside, and the record is loaded without asking for the owner." Test: would somebody from another project understand it?

### 2. What makes it up?

Three parts: **from where** (id from the request), **where it takes effect** (loading a record), **what is missing** (owner). Variants change one of these parts.

### 3. First search

It must find the original. If not, it is wrong. Simple text search first. [Searching](references/search.md).

### 4. Widen, one step at a time

| | Changes |
|---|---|
| 1 | The same function, other callers |
| 2 | Similar functions, other names |
| 3 | Other entrance: job, import, interface, old version |
| 4 | Other kind of data, same mistake |
| 5 | Other repositories, other languages, infrastructure |
| 6 | Same **wrong idea** in another form |

### 5. Judge each hit

Same problem / safe, because ... / unsure. Written in a table. The reason for "safe" is checked, and not felt.

### 6. When to stop?

If more than about 9 of 10 hits are noise, or two steps in a row bring nothing new. Write down what was **not** searched.

### 7. Prove

For the worst ones a harmless test. For the others, reading the way to the end is enough.

### 8. Repair at one place

So that the wrong way is **no longer possible**: function deleted, type demands it, database guarantees it. 14 single repairs only if there is no other way.

### 9. Leave a check

Search becomes a rule in the pipeline (Semgrep, CodeQL, linter, a test over all addresses). Tried: finds the original in the old version.

### 10. Tell it

Two sentences to all: what, how one recognizes it, what one takes instead. No blame.

## Done when

- The search finds the original
- Each hit has a judgment, unsure ones too
- Repair is as far down as possible, check runs
- Not searched: is written down

## Common mistakes

- Searching only for the name of the function.
- At once so wide that 900 hits come, and nobody reads them.
- First sibling found, happy, finished.
- Only in the own repository.
- "Safe", because the code looks tidy.

## Files

| Open | When |
|---|---|
| [references/search.md](references/search.md) | From text to structure to data flow |
| [references/kinds.md](references/kinds.md) | Typical families of mistakes |
| [references/failures.md](references/failures.md) | Too many, none, too much work |
| [references/example.md](references/example.md) | One missing `await` |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
