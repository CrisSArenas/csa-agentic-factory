---
name: docs-sync
description: "Brings docs and product together again: lists what changed, searches every place that names it, runs the quick start on a clean copy, repairs wrong before missing before unclear, deletes what is gone, and adds a check so that it stays right. Use after a release, after changes to commands, settings or interfaces, when new people or agents get stuck, or when the same question comes up again and again."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Docs sync

Missing docs cost time. **Wrong** docs cost trust, and for agents they are worse: an agent believes each line and carries it out. So the order is always: first take away what is wrong, then add what is missing. And the best docs are short, because each sentence has to be kept true.

## When to use

- After a release, or after a change to commands, settings, addresses, screens
- New colleagues or agents fail at the quick start
- The support answers the same question for the fifth time
- Two pages say different things

Collecting knowledge: `wiki`. Recording decisions: `decision-log`. Describing an interface: `api-design`. Text of a release: `ship`.

## Safety first

Read commands from docs before you run them, and use a closed place with invented data. Examples never contain real keys, names or addresses. Use `example.com` and clearly wrong values. Internal addresses and open weak points do not belong in public docs.

## Steps

### 1. What has changed?

Since the last time that docs and product fit:

```
git log --oneline LAST_TAG..HEAD
git diff --stat LAST_TAG..HEAD
```

Make a list of **names**: commands, switches, settings, addresses, fields, buttons, versions, limits. Each with: new, changed, gone.

### 2. Search for each name

In the whole project, also in `README`, `AGENTS.md`, comments, samples, error messages, mail templates, and in the help outside of it. `scripts/check_docs.py` finds broken links, and words that should be gone.

### 3. Do the quick start yourself

Clean copy, clean machine or container, only what stands there. Type everything literally. Each time you have to know something that is not written there is a finding. See [trying](references/try.md).

### 4. Order

| First | Why |
|---|---|
| Wrong and dangerous | Deletes, costs money, opens something |
| Wrong | Leads into nothing |
| Missing for the first success | People leave |
| Unclear | Takes time |
| Ugly | Last |

### 5. Repair

At the place where people are looking. Each fact in **one** place, and links from the others. Describe how it is **now**, and not what has changed: the changelog is for that. Rules for writing: [writing](references/write.md).

### 6. Delete

Pages about things that are gone, old pictures, "coming soon" from last year. If others link to it: a redirect.

### 7. Have it read

Somebody who does not know it does the most important task with the docs only. You watch, and say nothing.

### 8. Keep it true

Check links in CI, run important examples automatically, create lists of settings and commands from the code. And one line in the pull request: "Docs: changed / not needed, because ...".

## Done when

- A new person reaches the first success with the docs only, and the time is known
- No name from the "gone" list appears any more, except in the changelog
- Each command in the quick start was really run, with the version and the date
- What is not repaired stands in a list with an owner

## Common mistakes

- "From now on you can also...": tells the history instead of the state.
- The same fact on five pages. Four of them will be wrong soon.
- Pictures for everything. They are out of date first.
- Writing for the colleague who built it.
- Long introductions. People want the command.
- Having an agent "improve" the docs without trying them out.

## Files

| Open | When |
|---|---|
| [references/try.md](references/try.md) | Trying the quick start and examples |
| [references/write.md](references/write.md) | Kinds of pages, short rules, before and after |
| [references/failures.md](references/failures.md) | Everything is old, nobody writes, several versions |
| [references/example.md](references/example.md) | A quick start with five holes |
| `scripts/check_docs.py` | Broken links and old words |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
