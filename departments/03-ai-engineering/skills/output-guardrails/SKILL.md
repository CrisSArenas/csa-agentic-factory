---
name: output-guardrails
description: "Puts checks in code between a model's output and the place where it can do harm: form, meaning, rights, safe rendering, allowed actions, human approval, safe failure and review of what was blocked. Use when model output is shown, stored, sent, executed or used for decisions, when building SQL, HTML or commands from it, for refunds or messages by AI, when JSON breaks, or when a bot said something it must not."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Output guardrails

What a model writes is text from a stranger: mostly helpful, sometimes wrong, and now and then steered by somebody who has put an order into a mail. A prompt is a request. **Code is a rule.** So everything that must never happen is prevented by code, at the place where the harm would arise, and not by a sentence in the prompt. And you plan what happens if the check says no.

## When to use

- Output is shown, stored, sent, executed
- SQL, HTML, commands, addresses come from a model
- It decides or moves money, appointments, rights
- JSON breaks sometimes
- It has said something that it must not

How good it is: `evals`. Attacking it: `injection-test`, `ai-redteam`. What an agent may do at all: `permission-audit`.

## Safety first

Building checks is free. Needs a yes: making a check looser, switching it off, letting actions go out without a person. Blocked texts contain personal things: store briefly, few readers.

## Steps

### 1. Where does it go?

Each way out: page, database, mail, tool, file, other model. For each: what is the worst that could happen, can it be taken back?

### 2. Form

Schema with narrow kinds: lists of allowed values, lengths, limits. Structured output of the provider **and** check yourself. Cut off, refused, empty: these are normal answers, handle them.

### 3. Meaning

Do the numbers exist? Does the sum fit? Is the date in the future? Is the quote really in the source? By code, against real data.

### 4. Rights

With the rights of the **user**, and not of the program. "Order 88412" of somebody else: not allowed, no matter what the model thinks.

### 5. Safe at the destination

| Goes to | |
|---|---|
| Page | As text. Markdown through a cleaner, links and **pictures** only to known addresses |
| SQL | Parameters. Model writes SQL: only reading account, only certain views, time limit |
| Command | No text. List of actions with checked parameters |
| Mail | Receiver from the database, and not from the output |
| File | Name from you, fixed folder |

More: [places](references/places.md).

### 6. What needs a person?

Money above a limit, sending to outside, deleting, health, law, contracts. Show **what exactly** happens, and not "Allow?". [Approval](references/approval.md).

### 7. If the check says no

Once more with the error message -> safe answer -> person. At most twice. Never let it through quietly.

### 8. Speed and price

Cheap checks first. A second model as a guard only for what code cannot see, and measured: how much does it miss, how much does it block wrongly?

### 9. Attack it

List of 20 bad outputs, given directly to the check, without a model. All must be stopped. In the pipeline forever.

### 10. Look at it

How many blocked, why, were they right? Each week, 20 by hand.

## Done when

- Each way out has a check in code, and was attacked
- Nobody can trigger with words what they may not do with a button
- "No" leads to a sensible answer for the user
- Numbers about blocked and wrongly blocked exist

## Common mistakes

- "Do not reveal personal data" in the prompt, and nothing else.
- The same model is asked whether its answer is fine.
- Raw Markdown with pictures: an address with secrets in it is loaded, nobody has clicked.
- Repeats forever until the JSON fits.
- List of forbidden words, and "cocktail" is blocked.

## Files

| Open | When |
|---|---|
| [references/places.md](references/places.md) | Code for page, SQL, tools, files |
| [references/approval.md](references/approval.md) | When and how a person decides |
| [references/failures.md](references/failures.md) | Let through, blocked wrongly, breaks |
| [references/example.md](references/example.md) | Refunds by chat |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
