---
name: board
description: "Keeps one list of who does what, what waits for what, and what is proven, so that several agents, sessions or days work together without losing anything. Use to add, claim, finish or block tasks with factory board, to see the state of a running job, when work is shared between sessions, when tasks are 'done' without proof, or when nobody knows anymore what is open."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Board

The board is the memory of the work. Chats end, agents forget, people sleep. What stands on the board is still there tomorrow. Two rules make it valuable: what is not on it is not being done, and **done** is only what a check has confirmed.

## When to use

- Work goes over more than one session or day
- Several agents or people take part
- You want to know: what runs, what waits, what is stuck?
- Somebody says "ready", and you want to see the proof
- At the beginning of each session, before anything else

For one task in one sitting: not needed.

## Safety first

The board is a folder with plain files (`.factory/`). Everybody who has the project reads it. No passwords, no data of customers, no private things. `done` runs the command in the field "check" on your computer: look at checks that others have written, before you run them.

## Steps

### 1. Look first

```
factory board
```

`factory` means `python .factory/factory.py`, and in this repository `python tools/factory.py`.

### 2. Add tasks

```
factory board add "Save the photo" --agent backend-builder --check "npm test upload" --files "src/upload/**" --risk high
factory board add "Show the photo" --agent frontend-builder --needs T-01 --check "npm test profile" --files "src/profile/**"
```

A task without a check is a wish. What makes a good one: [tasks](references/tasks.md).

### 3. Claim one

```
factory board next --by builder-1
```

Gives the next task that is ready: everything before it is done, and no running task touches the same files. One holder, one task. Before you work, not afterwards.

### 4. Write down what others need to know

```
factory board note T-01 "Photos are stored as WebP. The name stays the same."
```

### 5. Found something else?

New task. Do not let the present one grow.

### 6. Finish

```
factory board done T-01
```

The tool runs the check. Only if it passes, the task is done. Without a command: proof in words, that somebody else can look at.

### 7. Stuck?

```
factory board stuck T-02 --why "Key for the map service is missing. Ines has it."
```

Who, what, since when. A stuck task with a good reason is half solved. A silent one is lost.

### 8. Decisions

```
factory board decide "Photos are at most 2,000 pixels" --why "Larger ones are never shown"
```

See `decision-log`.

### 9. At the end of a session

Each claimed task: done, note, or stuck. Nothing half open without a word. Then `handoff`, if somebody else goes on.

### 10. Once a day, for longer jobs

What is open for more than two days? What is claimed, and nobody works on it? Claims end by themselves after a time (`claim_minutes`).

Without the tool: a file `BOARD.md` with the columns task, owner, state, needs, files, check. Same rules, by hand.

## Done when

- Everything that runs is on it, with a holder
- Each finished task has a passed check or a proof
- Somebody new can go on with the board alone

## Common mistakes

- Working first, and updating the board in the evening from memory.
- "Check: works".
- Opening a finished task again for a new idea. New idea, new task.
- 80 tasks, of which 60 are from last year.
- Two lists: the board, and the one in the chat.

## Files

| Open | When |
|---|---|
| [references/tasks.md](references/tasks.md) | Writing tasks, states, files, risk |
| [references/failures.md](references/failures.md) | The board lies, is full, or is ignored |
| [references/example.md](references/example.md) | Three days, two agents, one crash |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
