# The factory runs, and something is strange

## A. It stops

| The tool says | Means | Do |
|---|---|---|
| The plan was refused | Tasks without a check, files that overlap, circles | Goal clearer, or write the tasks yourself |
| Same problem three times | It is stuck, and has noticed it | Read the last output. Brief, information, or right is missing |
| Time or budget used up | | `report.md`: what is ready? Then a smaller goal |
| Exit code 2 | It did **not run** | Never read as "fine". Agent command, login, settings |
| Exit code 3 | A part was not finished or not read | Which part? |

## B. It runs, and brings nothing

- Many rounds, small changes, the check stays red. Is the check right? Run it by hand on an untouched copy.
- Everybody waits for T-02. Longest chain. Put your best helper there, or cut T-02.
- Reviews send it back again and again, each time with something new. The reviewer needs a limit: "Only things that break the spec, are dangerous, or will surely hurt."

## C. Green, and wrong

- An agent made a test weaker. The tool looks for deleted and skipped ones. What it does not see: a changed number in an expectation. So look at the difference of the tests.
- All tasks are ready, and the goal is not. Somebody has forgotten a part between them. Step 9.
- Task outside of its files: the tool refuses. If it was needed: change the task, don't loosen the limit.

## D. Joining hurts

Conflicts in the same file: see `divide-work`, failures. Joined red, each part green: shared database in tests, order, two with the same idea. First join two, then the third.

## E. It gets expensive

`factory board log` and the report show tries and price for each task. Mostly two tasks eat 70%. Stop these, look at them yourself. Strong models for planning and reviews, normal ones for building, light ones for texts: setting `models`.

## F. Nobody can read that much

11 branches wait for a review, and each has 600 lines. Fewer at once. The factory is as quick as the person at the end.

## G. Something happened that should not have

An agent tried to reach something outside, a secret was in an output, a file in another folder was changed. Stop all. `factory gate` and a scan. If a secret was seen: change it. Then the question: which **right** made that possible? See `permission-audit`, `sandbox-setup`.

## H. After a crash

The board is the truth: who has which task, what was proven? Claims end by themselves after some time (`claim_minutes`). Copies lie in `.factory/worktrees`, branches begin with `factory/`. Start again: what is done stays done. Clean up old copies only after a look at what is in them.

## I. When to end it

- The third task in a row is not what was wanted
- More is corrected than built
- You no longer know what runs

Ending is no defeat. Take what is ready, write down what was learned, and go on with one agent.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
