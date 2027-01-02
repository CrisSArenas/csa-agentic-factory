# Factory line

Tickets go in on one side, and checked work comes out on the other. The tool runs it.

```
open -> building -> checking -> reviewing -> joined -> you approve
            ^____________|___________|
              back with the reason
```

## Use it when

- Tasks are clear, have a check, and keep arriving
- You want to start it and come back later

## How to run it

1. Put tasks on the board. Each one needs a check:

   ```
   factory board add "Show the delivery date" --agent frontend-builder --files "web/orders/**" --check "npm test orders"
   ```

2. Add the checks for the whole project in `.factory/config.json`. If a fresh copy needs preparation, set `setup`, such as `npm ci`.
3. Start small: `factory run line --agents 1 --minutes 20`
4. Look at the result. Then raise the number: `factory run line --agents 3 --minutes 60`
5. Repair the tasks marked STUCK: a clearer goal, a better check or a smaller task.
6. Look at the joined work: `git diff HEAD...factory/integration`
7. Accept it: `git merge factory/integration`

## What the tool does for you

- Each task gets its own copy of the code and its own branch. Your files are not touched.
- It runs the checks itself. An agent cannot say "done".
- It refuses work outside the task's files, secrets in files, and deleted or skipped tests.
- A second agent reviews each task. Tasks marked `--risk high` also get a security review.
- It tests the work again after joining. If the joined result fails, it takes the work out.
- It stops a task after the round limit, or after the same problem three times.
- If you commit new work in the meantime, the next run takes it in.
- If you stop it, the next run continues.

## What you do in the morning

| Look at | For |
|---|---|
| `factory board` | What is done, what is stuck, and why |
| `.factory/runs/`, the newest `report.md` | Tries, time and cost for each task |
| The change, tests first | Did a test get weaker? Files you did not expect? |
| The app itself | The main task, once, by hand |

Then merge, or write one line on the board saying what is wrong, and let it run again.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| Everything passes, and it is bad | Weak checks | Improve the checks first. The line is as good as they are |
| Many tasks wait | They share files, or one comes before all | Narrower `--files`. Do the shared thing first |
| The first task fails in the copy | Packages are missing there | `setup` in the configuration |
| It is slow | The checks take ten minutes | Quick ones for the task, all of them after joining |
| You cannot keep up | More is built than you can read | Fewer agents. Your time is the limit |

## Watch out

- Claims are safe on one computer. Do not run the line on two computers with the same board.
- For long runs without a person, use a closed environment. See the `sandbox-setup` skill.

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
