# Story loop

Builds a list of small tasks, one after another. Each round uses a fresh agent.

## Use it when

- A feature is planned as small tasks, and each has a check
- The tasks depend on each other, so that many agents at once would not help

Tasks that do not touch each other? The [factory line](../orchestrators/factory-line.md) does several at the same time.

## Run it

```
factory board add "Save the photo" --agent backend-builder --files "src/upload/**" --check "npm test upload"
factory board add "Show the photo" --agent frontend-builder --needs T-01 --files "src/profile/**" --check "npm test profile"
factory run story --minutes 45
```

Or let it be planned: `factory run goal "Members can add a photo to their profile"`. It puts tasks on the board and stops, so that you can read them.

## One round

1. Take the next ready task.
2. A fresh agent receives the task, its files, its check, and what earlier tasks have left as notes.
3. The tool runs the checks, and a second agent reviews.
4. Passed: join it and take the next task. Not passed: give the reason to the next round.

## It stops when

Every task is done, the time is up, or a task is stuck. Other tasks continue when one is stuck.

## Good tasks

| Too big | Right size |
|---|---|
| "Build the profile page" | "Show name and photo on the profile page" |
| "Add login" | "Refuse a wrong password with a clear message" |
| "Write tests" | Nothing. The test belongs to the task that it proves |
| "Improve the upload" | "A photo above 10 MB is made smaller before the upload" |

A task is small enough when one fresh session can do it, and when its title is a sentence that is true afterwards.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| A task is stuck after five rounds | Too large, or the check is unclear | `factory board` shows the last problem. Cut the task in two |
| Each task is green, the whole does not work | Nobody had a task for the whole | Add a last one: the complete way, tried as a user |
| Later tasks undo earlier ones | The shared form was never agreed | First task: names and types. Then everything else |
| It builds more than you wanted | The limits are missing | `--files`, and a sentence "not included" in the title or note |

## Good to know

- Put the riskiest task first. If it fails, you have lost one round and not ten.
- After two tasks, look at the result yourself. Is it going where you wanted?

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
