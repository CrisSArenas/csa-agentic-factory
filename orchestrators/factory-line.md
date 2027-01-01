# Factory line

Tickets go in on one side, and checked work comes out on the other. The tool runs it.

```
open -> building -> checking -> reviewing -> joined -> you approve
            ^____________|___________|
              back with the reason
```

## Use it when

- Tasks are clear, have a check, and keep arriving.
- You want to start it and come back later.

## How to run it

1. Put tasks on the board. Each one needs a check.
2. Add the checks for the whole project in `.factory/config.json`.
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
- If you stop it, the next run continues.

## Watch out

- The line is as good as its checks. Weak checks let weak work through.
- Claims are safe on one computer. Do not run the line on two computers with the same board.
- For long runs without a person, use a closed environment. See the `sandbox-setup` skill.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
