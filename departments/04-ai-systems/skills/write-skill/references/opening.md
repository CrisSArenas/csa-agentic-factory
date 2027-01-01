# That it opens

Before each job, the model only sees name and description of **all** skills. It decides by this, whether it reads one. So the description is not an advertisement. It is a signpost.

## Before and after

| Bad | Good |
|---|---|
| "Helps with databases" | "Changes tables that are in use without downtime: add, write both, fill, move, remove. Use before any migration on a live database, for renames, new required columns, large indexes, or when a migration has blocked production" |
| "The ultimate guide to world-class tests" | "Writes the failing test first ... Use for new behavior, when fixing a fault ..." |
| "Use this skill always" | Nobody can keep that |

Form: **what** (verb, concrete) + **Use when** (situations, words of the askers, signs).

- Words that people type: "slow", "doesn't work", "too expensive", and not only technical terms
- Names of things: file kinds, products, error texts
- Also cases in which they do not think of it: "before saying a prompt is better"
- Not for: if there is a similar one: "For tests in the browser use `browser-check`"
- In the third person: "Writes ...", and not "I help you"

## Not too much

If the description contains all steps, the model often works by it, and does not open the file. So: what and when, and **not how**.

## Name

Small letters, digits, hyphens, at most 64, the same as the folder. Verb or thing that one recognizes: `schema-change`, not `db-helper-2`.

## Test

20 sentences. Ten should open, ten should not, and these should be **near**:

```json
{"request": "Rename column cust_nm in production", "should_open": true}
{"request": "Which tables do I need for a library app?", "should_open": false}
```

The second one sounds alike, and belongs to another skill. Easy no-cases ("What is the weather?") tell nothing.

Each one in a fresh session, three times, with all other skills installed. Written down: which one opened?

| Result | Do |
|---|---|
| Does not open | Words of this sentence are missing |
| Opens wrongly | Too general, or "Not for" |
| Two compete | Draw the border in both, or join |
| Opens for what the model can do alone anyway | Fine, or delete the skill |

## Many skills

Each costs its description, always. With 200, some are shortened or not seen. Group into packages, install only what fits to the work. Not opened in three months: away.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
