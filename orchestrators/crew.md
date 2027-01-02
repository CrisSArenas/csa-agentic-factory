# Crew

A lead divides a large job between specialists, watches them, and changes the plan when reality changes.

```
                 factory-manager
        +------------+------------+
   planner       builders      reviewers
                     |
                 integrator
```

## Use it when

- The job is long and needs different skills
- The plan will change on the way

## Say this to begin

```
You are the factory-manager. Goal: ONE SENTENCE. Done when: WHAT I CAN CHECK.
Limits: at most 3 agents at once, HOW MUCH time, HOW MUCH money. Not included: WHAT.
Show me the plan in ten lines before you start anyone. Report after every second task.
```

## How to run it

1. The manager agrees on goal, budget and limits with the owner.
2. The `planner` agent makes the tasks. They go on the board.
3. The manager starts the tasks that are ready, three at most in the beginning.
4. Specialists work only on their own task and files, and return a proof.
5. The `tracker` agent reports regularly what is stuck or strange.
6. The manager changes the plan after each result: add, drop, reorder.
7. The `integrator` agent joins the work. Reviewers look at the joined result.
8. At the limit of the budget, stop and report, even if it is not finished.

## Roles

| Role | May do | May not do |
|---|---|---|
| Manager | Start agents, change the plan | Approve its own work, build |
| Specialist | Change its own files | Start other agents |
| Reviewer | Read and judge | Change code |
| Owner | Approve, stop, change the goal | Nothing is forbidden to you |

## A report you should get

```
Goal:     customers can download invoices. Reached: partly (4 of 6 promises)
Done:     T-01 to T-04, joined, all 231 tests green after joining
Stuck:    T-05 needs the key of the mail service. Ines has it
Changed:  T-06 dropped. Nobody uses the old export, asked on Tuesday
Decide:   old invoices without a PDF: create them now (1 day), or show a message?
Cost:     62 percent of the time, 48 percent of the money
```

If a report has only "done" in it, ask what was **not** done.

## When it goes wrong

| Sign | Usual reason | Do |
|---|---|---|
| The manager begins to build | It seemed quicker | Stop it. Then nobody sees the whole |
| Everything is 90 percent done | Too many things at once | At most three open. Finish before you start |
| Each part is green, the whole is not | Joined at the end | Join after each part, and run all checks |
| The plan is from Monday, and it is Thursday | Results did not change it | After every second task: is it still right? |
| Reports without proof | It was not asked for | No command, no "done" |

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
