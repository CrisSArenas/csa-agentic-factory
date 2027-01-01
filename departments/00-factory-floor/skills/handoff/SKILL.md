---
name: handoff
description: "Writes a short note with which another session, agent or person can go on at once: goal, real state with the command that shows it, next step, what failed, open questions. Use before ending unfinished work, when a conversation gets long and early details fade, when somebody else takes over, before holidays, or to pick up work that somebody left behind."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Handoff

The next one has nothing but this note. Not your head, not the chat, not the feeling for where it is dangerous. The test for a good one is simple: could a stranger do the next step within **one minute**? Most notes fail because they tell the story of the day, and not the state of the thing.

## When to use

- You stop, and it is not ready
- The conversation is long, and early details get lost
- Somebody else takes over
- Before a pause of more than a day, also for yourself
- You take over, and there is **no** note: [taking over](references/taking-over.md)

## Safety first

The note is a file that others read. No passwords, no tokens, no data of customers. Name the place: "Key is in the store under `maps/test`." Something half changed in production? This does not wait for a note: call.

## Steps

### 1. Bring it into a state that one can describe

The smallest safe point: tests green, or red with a known reason. Nothing half in a database. Commit onto a branch, also if it is not pretty: "wip: upload, test for 14 MB red".

### 2. Update the board

Done, stuck, note. What is on the board does not have to stand in the note again.

### 3. Write, at most one page

```
Goal:          what we want, in one sentence. For whom
State:         what works now, with the command that shows it
Changed:       branch, files, and things OUTSIDE of git (settings, database, keys)
Next step:     the exact first action
Then:          two or three headings
Tried, failed: what not to repeat, and why
Believe:       guesses, marked as guesses
Open:          question -> who can answer it
Careful:       what bites
```

### 4. Facts first, and with proof

"Upload works for photos up to 10 MB (`npm test upload`, 11 passed). 14 MB: red, see next step." Not: "Upload is almost ready."

### 5. The next step, so exact that one need not think

"Open `web/upload/shrink.ts:42`. The canvas is too large for old phones. Draw it in two steps. Then `npm test upload -- -t 14MB`."

### 6. What failed

The most expensive part to learn again. What, why, where the trial lies.

### 7. Things outside of git

Most often forgotten: a flag that is on, a server that runs, a test account, a column that was added by hand, a mail that somebody is waiting for.

### 8. Read it as a stranger

Is each name explained? Is each file there? Run the commands that you have written down, **once**.

### 9. Save it, and say where

`HANDOFF.md` on the branch, or the note of the task. The newest one only. Old ones are in the history.

## Done when

- Somebody who never saw the conversation has begun without a question
- Each statement about the state has a command
- What runs or was changed outside of git is named

## Common mistakes

- "First I did ..., then I noticed ..." That is a diary.
- "Tests pass." Which ones, when?
- Failed tries left out, because they are embarrassing.
- Next step: "go on with the upload".
- The note contradicts the code, because it was written an hour before the end.

## Files

| Open | When |
|---|---|
| [references/taking-over.md](references/taking-over.md) | You take over, with or without a note |
| [references/failures.md](references/failures.md) | The next one was stuck anyway |
| [references/example.md](references/example.md) | The same evening, two notes |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
