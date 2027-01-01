---
name: refactor
description: "Changes the form of code without changing what it does, in small steps that stay green, so that the next change becomes easy. Use when a feature is hard because of the present structure, when the same change has to be made in many places, before touching old code, for moving, splitting, renaming or removing things across many files, or when code has become too tangled to understand."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Refactor

Tidying up code is like tidying up a kitchen: one does it in order to cook. If you cannot say which next change becomes easier, leave it. And while tidying, nothing new is cooked: **either** the form changes, **or** the behavior. Never both in one step, because then nobody can see which of them was the mistake.

## When to use

- The next feature is hard, because of how it is built
- One change, and always eight places
- Old code that nobody dares to touch
- Moving, renaming, splitting, removing over many files

Not: code that works and that nobody touches. New behavior: `build`. Only shorter and simpler in a fresh change: `simplify-code`. The form of the complete system: `architecture`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Steps within a module, with tests | Public names, database, formats that others read |
| | Large moves: they disturb everybody's open work. Agree on a time |

## Steps

### 1. What becomes easier?

One sentence: "Afterwards, a new kind of payment is one file, and not nine places." Measure it at the end.

### 2. Is there a net?

Tests that protect the behavior? Turn a line: does one become red? If not: first record what it does **today**, also the strange things. `test-first`, kinds, old code.

### 3. Draw the goal

Ten lines on paper: how is it called in the end, who knows whom? Small goal. Not the perfect one.

### 4. Cut into steps

Each one takes minutes, and everything is green after it. The steps are always the same few: [moves](references/moves.md). Use the tools of the IDE: rename, move, take out. They make no typing errors.

### 5. One step, checks, save

Red? Back to the last green, and take a smaller step. Do not repair forward for half an hour.

### 6. Large: old and new beside each other

1. New form, used by nobody
2. Old entrance calls the new inside. Or: one caller after the other moves
3. Old one away

After each part, one can stop and release. No branch for three weeks.

### 7. Strange things

"Why does it add 1 here?" Do not repair it on the way. Write it down. It can be a fault, or the only thing that saves accounting. Ask, own change.

### 8. Clean up completely

Old name, old file, old switch, comments, documentation. Two ways side by side are worse than the old one alone.

### 9. Compare

Is it **really** simpler? Fewer lines to read, fewer places, fewer things to know? If not: throw it away. That happens, and it is fine.

### 10. Do the change for which you did it

Now. Otherwise you will never know if it was worth it.

## Done when

- Tests are green, and were **not** changed (except for names)
- The sentence from step 1 is true, shown with the next change
- Nothing of the old one is left
- Speed and size are as before

## Common mistakes

- Form and behavior in one change.
- Joining two things that only look alike today.
- A new layer, so that it is "clean".
- "We need two weeks for refactoring." Rather an hour, before each change, at the place where you work.
- 2,000 moved lines and three changed ones in one pull request. Nobody finds the three.

## Files

| Open | When |
|---|---|
| [references/moves.md](references/moves.md) | The small steps, and when which |
| [references/large.md](references/large.md) | Over many files, weeks, teams |
| [references/failures.md](references/failures.md) | Stuck, red, or worse than before |
| [references/example.md](references/example.md) | Nine places for one kind of payment |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
