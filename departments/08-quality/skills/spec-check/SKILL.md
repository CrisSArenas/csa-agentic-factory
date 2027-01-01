---
name: spec-check
description: "Compares finished work with what was promised: turns the spec, ticket or message into numbered promises, finds proof for each one, marks it met, partly, missing, different or cannot tell, lists extras nobody ordered, and sends gaps back as tasks. Use when a feature with a written goal is called done, before acceptance or payment, when an agent says 'all implemented', or when the spec and the product may have drifted apart."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Spec check

Code can be clean, fast and tested, and still not be what was ordered. This check does not ask "is it good?" but **"is it what we agreed?"** It starts at the spec and walks to the product. Whoever starts at the code will find that the code does what it does.

## When to use

- Somebody says "done", and there is a spec, ticket, offer or message to compare with
- Before acceptance, payment or a promise to customers
- An agent reports that everything is implemented
- Nobody knows any more if the spec still describes the product

Quality of the code: `review-code`. No spec yet: `spec`. Do the tests protect the promises: `test-audit`.

## Safety first

Try things in a test system with invented data. Some promises can only be tried by deleting, paying or sending. Do that only where nothing real happens. Do not change the spec during the check, and do not change the code.

## Steps

### 1. Collect what was agreed

The spec, and also later decisions: comments in the ticket, decision log, mails that the owner names. Newer beats older, if the same person had the right to decide. Write down the version and the date. Two sources disagree? That is the first finding.

### 2. Break it into promises

One promise, one line, one number. Each has to be something that is true or false. Include what is easily overlooked:

- **Limits:** size, time, number, "at most", "only"
- **What must not happen:** "never shows prices of others"
- **Error cases:** what does the user see?
- **Silent words:** "as before", "like in the old system", "also in the app"

How to do it: [promises](references/promises.md).

### 3. Order by harm

Which broken promise would hurt most? Start there, in case time runs out.

### 4. Find proof

For each promise, the strongest proof you can get:

| Strong | You did it yourself and saw it |
|---|---|
| Good | A test that fails when the promise is broken |
| Weak | The code looks like it |
| None | Somebody says so |

For the most important ones, only strong or good proof counts. More in [proof](references/proof.md).

### 5. Give each promise one word

| Word | Meaning |
|---|---|
| met | Proof is there |
| partly | Write exactly which part is missing |
| missing | Not there |
| different | There, but not as written. Perhaps better, but nobody decided it |
| cannot tell | No proof possible at the moment. Name what you would need |

### 6. Walk the other way

Go through the change and ask for each part: which promise does this belong to? What is left over is an **extra**. Extras need an owner, tests and care, so somebody has to want them.

### 7. Report and hand back

Put the verdict first: **accept**, **accept with open points**, or **do not accept**. Each gap becomes a task with the number of the promise. "Different" goes to the owner: change the product, or the spec?

### 8. Update the spec

Only after the decision of the owner, and with date and reason. Afterwards, the spec and the product say the same.

## Done when

- Every promise has one word and a proof, or a task
- The five most important promises were tried by you
- Extras are listed, or "none" is written
- Nobody changed the spec quietly to make it fit

## Common mistakes

- Starting from the code.
- "Partly" without saying which part.
- Counting: "38 of 40 met". The two missing ones may be the reason for the whole order.
- Leaving out limits, because they are hard to measure.
- Reading a test name and not the test.
- "That is obviously what they meant."

## Files

| Open | When |
|---|---|
| [references/promises.md](references/promises.md) | Turning sentences into promises |
| [references/proof.md](references/proof.md) | Which proof fits which promise |
| [references/failures.md](references/failures.md) | Vague, contradicting or old specs, disputes |
| [references/example.md](references/example.md) | Checking an export feature |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
