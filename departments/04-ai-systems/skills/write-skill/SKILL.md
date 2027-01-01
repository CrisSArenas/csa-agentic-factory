---
name: write-skill
description: "Writes, tests and improves skills that change what an agent does: watched without the skill first, only what is missing, a description that opens at the right moment, steps with a checkable end, details in files, and a comparison with and without. Use when the same instructions are given for the third time, a method should be shared, a skill does not open or opens too often, or a collection of skills must be cleaned."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Write skill

A skill is a method that is read exactly when it is needed. It is worth it only where an agent without it does something **differently from what you want**. Most skills explain things that the model knows anyway, and thereby take room. So do not begin with writing. Begin with watching: where does it go wrong? These five places are your skill. And its most important line is the description, because without it nobody opens the rest.

Checked on 2027-01-01: [format of skills](https://agentskills.io/specification).

## When to use

- You explain the same thing for the third time
- A method of your team shall be followed by all
- A skill does not open, opens wrongly, changes nothing
- Too many skills, nobody knows which ones help

Rules that always hold for a project: `learn` (rule file). Knowledge to look up: `wiki`. In this repository: `make-your-own.md` in `docs`.

## Safety first

Scripts in a skill run with your rights. Write only what is needed, without network, without secrets. Before taking over a foreign one: `skill-scan`. Publishing needs a yes.

## Steps

### 1. Watch without

Three real jobs, without the skill. Write down word for word: what went wrong, what was missing, what was **good anyway**.

### 2. Is it a skill?

| | |
|---|---|
| Holds always, in one sentence | Rule file |
| Must never happen | Check or lock by code |
| Method for a certain kind of work | **Skill** |
| Only facts | Wiki |

### 3. Only what is missing

For each place from step 1 one remedy. With the reason. What was good anyway does not get a line.

### 4. Description

What it does, then "Use when ..." with the words that people really say. Up to 1,024 letters. [Opening](references/opening.md).

### 5. Steps

Actions in order. Where several ways are right: say by what one decides. Where only one is right: say exactly which. An end that can be checked.

### 6. Details into files

`SKILL.md` short (up to about 500 lines, better 150). Tables, examples, special cases into `references/`, each with a line on **when** one opens it. Repeated calculating into `scripts/`, with tests.

### 7. Does it open?

Ten sentences that should open it, ten similar ones that should not. Without naming it.

### 8. Does it help?

The three jobs again, **with**. Better than in step 1? And others, new ones. [Testing](references/testing.md).

### 9. Shorten

Line away, test. No difference: gone.

### 10. Keep it alive

Each time it did not help: a line changed, and not ten added. Date at things that get old.

## Done when

- Opens for 9 of 10, stays closed for 9 of 10
- With it clearly better than without, on jobs that were not used for writing
- Somebody else has used it without asking
- No secrets, scripts tested, `factory scan` clean

## Common mistakes

- "Best practices" that each model knows by heart.
- Description: "Helps with documents".
- Description tells the whole method: then nobody opens it.
- CAPITALS instead of a reason.
- One skill for five kinds of work.

## Files

| Open | When |
|---|---|
| [references/opening.md](references/opening.md) | Description, name, several similar ones |
| [references/testing.md](references/testing.md) | With and without, pressure, numbers |
| [references/failures.md](references/failures.md) | Is not opened, not followed, gets old |
| [references/example.md](references/example.md) | Release notes of a team |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
