---
name: spec
description: "Writes down what will be true for the user afterwards, with checks that anyone can run, limits, and what is left out, so that somebody else can build it without asking. Use before building a feature that touches several files or people, before giving work to agents, when 'done' is unclear, for acceptance criteria, or to find out afterwards what was promised."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Spec

A spec is a promise that can be checked. Not a novel about the feature, and not a design for the code. A good one is short, and somebody who was not there can say at the end: kept, or not kept. The most valuable part is mostly two lines: what we do **not** do, and what happens when something goes wrong.

## When to use

- A feature that touches more than one file or person
- Somebody else, or an agent, will build it
- "Done" means something different for each one
- Afterwards, when nobody knows what was promised

Not for a small change, and not when the goal is still vague. Then first `interview`.

## Safety first

Writing is free. If the spec contains rights, personal data, money or deletion, then somebody who may decide it reads exactly these lines and says yes.

## Steps

### 1. Goal and reason

One sentence each: "Customers download their invoices by themselves. Support gets 140 requests a month for it." With the number, one knows later if it was worth it.

### 2. What can the user do afterwards?

From their view, in the present tense. "A customer opens an order and downloads the invoice as a PDF." Not: "An endpoint is added."

### 3. Checks

The heart. For each thing at least one, and for the complete feature these six kinds:

| Kind | Example |
|---|---|
| Normal | Order with an invoice: PDF opens, sum equals the one of the order |
| Empty | Order without an invoice: text "ready on the next working day", no button |
| Wrong | Number that does not exist: "not found", no technical message |
| **Not allowed** | Order of another customer: "not found", and a line in the audit log |
| Something else is broken | Storage does not answer: message after 3 s, button to try again |
| Limit | 400 pages: ready within 10 s |

Each with a number or a visible result. Form: when ..., then ... More in [checks](references/checks.md).

### 4. Limits

Speed, size, cost, privacy, who may, languages, devices, until when. Only what is special here.

### 5. Not included

"No invoices before 2024. No sending by mail. No changes at the layout." Each line saves a discussion.

### 6. Risks and open questions

What do we not know? Settle it now, or make it the first task. An open question in the middle of a spec is a hole in the floor.

### 7. What must not change

What works today and hangs on it: "The report for accounting still reads the same table."

### 8. Shorten

Strike out each sentence that would not change what is built. Goal: one to two pages. Longer? Then it is two features.

### 9. Let it be read

By somebody who builds: "What would you have to guess?" Each answer goes into it. Then the yes of the owner.

### 10. Keep it true

If something changes while building: change the spec **first**, with a date. Otherwise, in the end nobody checks against it.

The template is [SPEC.md](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/templates/SPEC.md).

## Done when

- Somebody who was not there could check each line with yes or no
- All six kinds of checks are there, or it says why one does not apply
- The builder has no question left
- The owner has said yes, also to "not included"

## Common mistakes

- Words without a measure: quick, easy, modern, robust, as usual.
- The design in it: tables, classes, libraries. How is the matter of the builder.
- Only the normal case.
- Who may **not** is missing.
- 14 pages that nobody reads, and the important thing stands on page 9.

## Files

| Open | When |
|---|---|
| [references/checks.md](references/checks.md) | You write checks, or "done" is vague |
| [references/failures.md](references/failures.md) | The spec is too long, too vague, or ignored |
| [references/example.md](references/example.md) | A complete one, with what it prevented |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
