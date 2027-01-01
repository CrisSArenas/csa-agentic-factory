# Tasks and states

## A good task

| Field | Good | Bad |
|---|---|---|
| Title | "Photos above 10 MB are made smaller before the upload" | "Upload stuff" |
| Agent | One role from the departments | "team" |
| Files | `web/upload/**`, `tests/upload/**` | `**` |
| Needs | `T-01` | (in the title: "after the other thing") |
| Check | `npm test upload` | "looks good" |
| Risk | high, normal, low | all high |

The title says what is **true** afterwards. Then one sees whether it is.

## Checks that are no tests

| Work | Check |
|---|---|
| Text | `python tools/links.py docs/help.md`, or "Ines has read it" with a date |
| Look | Picture in the note, place in the program |
| Research | File with the answer, each fact with a source |
| Data | Query with the expected number |
| Setting in a program of others | Screenshot, or the command that reads it |

If a command is possible, take a command. It does not get tired.

## Risk

| | Means for the tool |
|---|---|
| low | The check is enough |
| normal | Check and a review |
| high | Check, review, security review, skeptic |

Files that smell of logins, payment, secrets, migrations, builds raise the risk by themselves. You may raise it, and not lower it silently.

## States

```
open -> claimed -> done
           |----> stuck -> reopen -> open
           |----> dropped (with a reason)
```

- **open**: may be taken, if its needs are done
- **claimed**: somebody works on it, with a time. After `claim_minutes` another one may take it over
- **done**: the check has passed. The tool notes when, and with which result
- **stuck**: cannot go on. Reason is a must
- **dropped**: will not be done. Also with a reason, because somebody will ask

## Files

They protect against collisions: `next` gives out nothing that touches the files of a running task. So write them as **narrow** as possible. `src/**` for a small change blocks everybody.

During `factory run`, an agent that changes something outside of its files is refused. If it was needed: change the task, with a note why.

## How many?

For the next days: 5 to 20. Everything else belongs to where you collect ideas, and not here. A board that one can see at a glance is used. A long one is not.

## Words that help

`upkeep` in the title or as a mark: small things that `factory run upkeep` may do. Everything else: no system of marks with twelve colors.

## Useful commands

| | |
|---|---|
| `factory board --watch` | Stays open and shows what changes |
| `factory board log` | What happened when |
| `factory board reopen T-01` | The check was wrong, or it came back |
| `factory board drop T-01 --why "..."` | |

## Titles: what is true afterwards

| Instead of | Write |
|---|---|
| "Look at the login" | "It is known why logins fail on Mondays" |
| "Tests" | "A wrong password gives 401, tested" |
| "Refactor orders" | "Orders are calculated in one place" |
| "Talk to Ines" | "Ines has decided about the limit" |
| "Deploy" | "Version 1.8 runs for everybody" |

One can say yes or no to each on the right side. On the left side, nobody ever knows if it is ready.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
