---
name: make-plan
description: "Turns a clear goal into small ordered tasks, each with an owner, its files, what it needs and a check, with the largest unknown first and a way back. Use when work takes more than one step or session, before several agents start, for risky changes that go in phases, when a plan has to be estimated, or when a running plan no longer fits."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Make plan

A plan is not a list of what will happen. It is a list of **guesses, in the order in which it is cheapest to be wrong**. So the unknown comes first, each step can be shown working, and after step two one may throw the rest away without a loss.

## When to use

- The goal is clear, and the work is more than one sitting
- Several agents or people take part
- Something large is moved or replaced while it runs
- "How long will it take?"
- The present plan no longer fits

Not for one or two steps: do them. Goal still open: `spec`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, trying in a throwaway copy, writing the plan | The plan itself, if it contains something that cannot be undone |

## Steps

### 1. Look at the real thing

Open the files that will change. Who calls them? Which tests exist? Run them. A plan from memory is a plan for another program.

### 2. Name what you do not know

"Can the library do this?" "How many old records have no date?" For each: a small trial, at most two hours. These are the first tasks.

### 3. Cut thin slices

Each slice goes through all layers and can be **shown**: one field, from the page to the database. Not: first all tables, then all servers, then all pages. More ways to cut: [cutting](references/cutting.md).

### 4. Give each task five things

| | |
|---|---|
| Result | One sentence: "A photo is stored and shown" |
| Owner | One |
| Files | Which it may change |
| Needs | Tasks that must be ready before |
| Check | A command, or something that somebody else can see |

Size: one agent, one fresh session. About half an hour to two hours of work. If you cannot name the check, it is not a task yet.

### 5. Risk

Login, rights, payment, secrets, data, builds: high. They get more reviews. The tool raises it by itself for such files.

### 6. Large changes in three phases

Add the new -> move the callers, in groups -> remove the old. After each phase, everything works, and one could stop.

### 7. Way back

For each step that touches data or users: how do we undo it, and until when is that possible? One step has no way back? Put it as late as possible, alone, with a yes.

### 8. Read it as the builder

"What would I have to guess?" Put it in.

### 9. Onto the board

```
factory board add "Save an uploaded photo" --agent backend-builder --files "src/upload/**" --check "npm test upload" --risk high
factory board add "Show the photo" --agent frontend-builder --needs T-01 --files "src/profile/**" --check "npm test profile"
```

Or let it be planned from the goal: `factory run goal "..."`. It stops after the plan, so that you can look.

### 10. Look again after the second task

Were the guesses right? If not: plan the rest anew. That is no failure. It is what the order was made for.

## Done when

- Each check of the spec belongs to a task
- Nothing needs something that comes later
- Tasks that run at the same time share no files
- The largest unknown is settled by the end of the first day

## Common mistakes

- By layers: in week three, one sees something for the first time.
- "Write tests" as a task at the end. Tests belong to the task that they prove.
- Every detail of step nine, before step one is known to work.
- 40 tasks for a day's work.
- No room for what always comes: joining, a surprise, a review.

## Files

| Open | When |
|---|---|
| [references/cutting.md](references/cutting.md) | Ways to cut, sizes, estimating |
| [references/failures.md](references/failures.md) | The plan does not hold |
| [references/example.md](references/example.md) | A new payment provider, while the shop runs |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
