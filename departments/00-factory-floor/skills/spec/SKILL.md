---
name: spec
description: "Writes a short spec that says what to build, how we will know it works and what is left out. Use after the goal is agreed and before planning or building a feature."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Spec

## When to use

- A feature touches more than one file or more than one person.
- Someone else, or another agent, will build it.

## Steps

1. Start from the agreed goal. If there is none, use the `interview` skill.
2. Describe what the user can do afterwards, not how the code will look.
3. Write checks that anyone can run. Cover the normal case, an empty case, a wrong input and a failure of something outside your control.
4. Name the limits: speed, size, cost, privacy and who may do it.
5. Write what is not included.
6. Mark what is still unknown. Settle it now, or make it the first task.
7. Remove every sentence that would not change what gets built.

## Format

Use [the spec template](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/templates/SPEC.md), or these headings: Goal, Users, What they can do, Checks, Limits, Not included, Risks, Open questions.

A good check: *"Uploading a 20 MB file shows an error within 1 second and saves nothing."*
A bad check: *"Uploads should work well."*

## Done when

- Each thing the user can do has at least one check.
- A builder could start without asking a question.
- It fits on about two pages. If it does not, split the feature.

## Common mistakes

- Writing the design into the spec. Say what, and leave how to the builder.
- Forgetting who is *not* allowed to do it.
- Checks with words such as fast, easy or robust and no number.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
