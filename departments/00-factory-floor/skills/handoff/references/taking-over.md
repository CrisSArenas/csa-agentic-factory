# Taking over

## With a note

1. Read it completely. Then the board
2. **Check the state.** Run the command that stands under "State". Is it as written? If not: stop, and find out what has changed since
3. Look at the last commits and at what is not committed: `git log --oneline -10`, `git status`, `git diff`
4. Say the goal back, in one sentence, to the owner. Goals change overnight
5. Do the next step
6. Ask the one before, if they can be reached: once, with all questions

Trust the facts with a command. Be careful with the line "Believe".

## Without a note

Somebody has gone, or a session has died. Collect, before you change anything:

| Look at | Tells |
|---|---|
| Board, and notes at the tasks | What was meant |
| `git log --all --oneline -30`, branches by date | Where the last work lies |
| `git status`, `git stash list`, other copies (`git worktree list`) | What was not committed |
| The newest files | `git log -5 --stat`, and dates in the folder |
| Tests | What is red? Was it red before? Try the state of last week |
| Open pull requests, comments | |
| `.factory/runs`, `report.md`, `lessons.md` | What the factory has tried |
| Running things | Servers, jobs, flags, test accounts |
| People | "What did they say last?" |

Then write the note that was missing, **for yourself**: goal, state, next step. And let somebody confirm the goal.

## Go on, or anew?

| Situation | |
|---|---|
| Tests are there, it is readable | Go on |
| Much code, no test, nobody understands it | Look at what it can do, write two tests, then decide |
| A day of work, strange, and the goal is clear | Begin anew, and use the old one as a source of ideas |
| Half changed data | First bring it into a clean state. Then think |

Do not throw anything away on the first day. A branch costs nothing.

## Taking over from yourself

After three weeks of holiday you are a stranger. Read your own note as if it came from somebody else. And write the next one a little better.

## To an agent in a new session

A new session has no memory of the old one. What helps: the note, the board, the spec, and the sentence: "First check the state with the command. Then do the next step. If the state is not as described, stop and say so."

## First words to the owner

After looking, and before the first change, three lines:

> "I have it. State as in the note, checked at 9:04: 11 green, one red. I do the next step now, and have a result by about 10:30. One question: quality 0.7 is fine by decision 0022, right?"

So they know that somebody is there, that the state is true, and when they will hear something. And if the goal has changed in the night, they say it now.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
