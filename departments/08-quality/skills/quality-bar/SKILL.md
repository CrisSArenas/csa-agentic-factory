---
name: quality-bar
description: "Writes down the minimum quality of a project as commands with a clear yes or no, starting from today's real values, with protected limits, exceptions that end, and a rule for raising the bar. Use when a project starts, before agents work alone, when every review discusses the same things, when quality slips slowly, or when someone asks 'when is something good enough here?'."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Quality bar

Quality seldom falls with a bang. It sinks: one skipped test, one higher limit, one "only this time". A quality bar stops that, because it does not ask people but **commands**. It is the lowest line, and not the goal. Above it everybody may decide freely. Below it nothing gets in, no matter who wrote it and how urgent it is.

## When to use

- A new project, or agents are going to work alone
- The same discussion in each review
- "It used to be better"
- Nobody can say when something is finished

Setting up the automatic run: `ci-setup`. Are the tests worth anything: `test-audit`. Judging one change: `review-code`. Goals for a running service: `slo-design`.

## Safety first

The bar must not contain keys or private data, and it must not send anything out. Commands from a foreign project are read before they are started. Whoever is measured may not change the measurement: changes to the checks, limits and exceptions need the owner.

## Steps

### 1. What must never get worse?

Ask the owner for three to seven things. Offer suggestions by kind of project, see [catalog](references/catalog.md). More than ten: nobody will look at them.

### 2. Turn each into a command

With an exit code: 0 is good, everything else is bad. "Clean code" is no line. "The type check finds no error" is one. What cannot be a command belongs in the review, and is named there.

### 3. Measure today

Start with the real value of today, and not with a dream. Is there old debt? Then count it, and forbid only **new** debt. This way the bar can be valid from the first day.

### 4. Write `QUALITY.md`

What, command, limit, why, owner. One line each. Template in the [catalog](references/catalog.md).

### 5. Connect it

Put the commands into `checks` in `.factory/config.json`, so that agents run them too, and into CI as a required check. Quick ones first:

| When | Time | What |
|---|---|---|
| While working | seconds | Form, types, tests nearby |
| Before merging | under 10 minutes | All tests, build, secrets, packages |
| Each night | longer | Large tests, load, complete scans |

### 6. See it fail

Break each line once on purpose. A check that never failed is a hope. Write the date beside it.

### 7. Protect it

An owner's approval for changes to the bar itself: `QUALITY.md`, settings of the checks, pipeline, test limits. See [guarding](references/guard.md).

### 8. Exceptions with an end

Who, why, until when. The check fails on its own when the date has passed.

### 9. Raise it

Is the value better than the limit for four weeks? Pull the limit up. Each quarter: what never helped? Delete the line.

## Done when

- Each line has a command, a limit, a reason and an owner
- You have seen each one fail
- Today's main branch passes
- A change that weakens the bar needs a second person

## Common mistakes

- Dream numbers on the first day. After a week there are 40 exceptions.
- Rules without a command: "We write good tests."
- Measuring what is easy, and not what hurts.
- Slow bar. What takes 40 minutes gets skipped.
- Percentages as goals for people. Then the number is improved, and not the product.
- Exceptions without an end.

## Files

| Open | When |
|---|---|
| [references/catalog.md](references/catalog.md) | Suggestions by project, template |
| [references/guard.md](references/guard.md) | Quiet ways around it, exceptions, old debt |
| [references/failures.md](references/failures.md) | Ignored, too slow, gamed, emergency |
| [references/example.md](references/example.md) | An old project, no stop on the first day |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
