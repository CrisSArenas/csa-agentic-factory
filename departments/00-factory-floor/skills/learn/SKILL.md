---
name: learn
description: "Turns a mistake, a surprise or a finished job into one change that prevents the next one: by design, types, an automatic check, a test, and only last by a rule in AGENTS.md. Use after something went wrong twice, when a fault reached users, at the end of a job, when an agent repeats an error, or to clean up rules that nobody needs anymore."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Learn

"We will be more careful" is not learning. Nobody is careless on purpose, and nobody is careful at three in the morning. Learning means: afterwards, something is **different**, so that the same mistake is no longer possible, or is noticed by itself. And it also means: fewer rules, not more.

## When to use

- The same mistake for the second time
- Something reached users or the owner
- At the end of a job: what was harder than it should have been?
- An agent does the same wrong thing again and again
- `AGENTS.md` has grown to 300 lines

Once, and without harm? Write nothing. For large outages: `on-call`, reviews.

## Safety first

Looking and proposing is free. Changes at rules, checks and the pipeline concern everybody: with a yes, as a pull request. No names, no blame: it is about what made it possible.

## Steps

### 1. What happened, in one line

"The export contained 400 deleted customers." Fact, number, no reason yet.

### 2. How was it possible?

Not who, but: what made this step sensible? Ask on, until you reach something that you can **change**. Ask in two more directions: why was it not noticed before? Why was the harm so large?

### 3. Choose the strongest repair that is worth its price

| Strength | | Example |
|---|---|---|
| 1 | Impossible by design | Deleted customers lie in another table |
| 2 | The types do not allow it | `ActiveCustomer` is an own type |
| 3 | A machine finds it, always | Lint rule, check in the pipeline |
| 4 | A test finds it | Test for the export with a deleted one |
| 5 | The tool tells it at the right moment | Error text, template, default |
| 6 | A rule that somebody must read | Line in `AGENTS.md` |

Begin at the top. Most people begin at 6, because it costs nothing. It also brings almost nothing.

### 4. Worth it?

How often, how bad, what does the repair cost **each day**? A check that takes 4 minutes, for something that happens once in two years and hurts nobody: no.

### 5. Prove it

Make the old mistake on purpose. Is it stopped? If you do not try it, you have a hope.

### 6. The same elsewhere

Where else is this pattern? Once through the project (`variant-hunt` for holes).

### 7. A rule, if it must be

Before you add one: find one that you can change or remove. Form: what to do, and why, in one or two lines. "Use `activeCustomers()`, and not the table: it also contains deleted ones." How rules stay useful: [rules](references/rules.md).

### 8. Write it where it is needed

At the place where one makes the mistake. Not in a document "Lessons learned" that nobody opens.

### 9. Keep the good things too

What went surprisingly well? Why? Can we make it a habit, or a template?

## Done when

- The old mistake, made on purpose, is stopped
- The list of rules is not longer, or there is a reason
- Somebody new would fall into the good way by themselves

## Common mistakes

- Five repairs for one mistake. Take the strongest one.
- A rule for something that happened once.
- "Human mistake" as an end. There it begins.
- Only looking at what went wrong, and never at what was luck.

## Files

| Open | When |
|---|---|
| [references/rules.md](references/rules.md) | Writing, testing and throwing away rules for agents |
| [references/failures.md](references/failures.md) | It comes back, although we have "learned" |
| [references/example.md](references/example.md) | Three times the same mail to the wrong people |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
