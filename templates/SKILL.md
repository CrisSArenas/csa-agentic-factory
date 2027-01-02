# Template for a skill

Save it as `skills/name/SKILL.md`. The folder name and the `name` must be the same.

```
skills/name/
|-- SKILL.md             the method, 580 to 1,300 words
|-- references/          failures.md, example.md, and at least one more
|-- scripts/             only if they help, each with a test_ file
|-- assets/              only if a form helps: what people fill in
`-- evals/cases.json     requests that should open it, and some that should not
```

```markdown
---
name: small-letters-and-hyphens
description: "What it does in one sentence. Use when ..., with words people really type, also error messages."
license: YOUR-LICENSE
metadata:
  author: "YOUR NAME"
  source: "ADDRESS"
---

# Name

Two to four sentences with the one idea that changes how the work is done.

## When to use

- Situations that fit
- Not for ..., use `other-skill`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, trying in a copy | Everything that cannot be undone |

## Steps

### 1. Actions, not explanations

Each step ends with something that can be seen. Long tables go into `references/`, with a link at the step that needs them.

## Done when

- Something you can check

## Common mistakes

- What really goes wrong without this skill

## Files

| Open | When |
|---|---|
| [references/failures.md](references/failures.md) | The moment at which someone needs it |
```

**Before you share it**

- Did you watch three jobs without it? What exactly went wrong?
- Did the work get better with it, in new jobs too?
- Does it open for five real requests, and stay closed for five similar ones?
- Are facts about products looked up, with the page and the date?
- Did you scan it with `factory scan`?
- Is there at least one agent that names it?

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
