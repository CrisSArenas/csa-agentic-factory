# The five loops

## Story

Takes the tasks of the board, one after the other, each in a **fresh** session. Only the board and the files go over from one to the next. That is on purpose: old thoughts do not pile up.

Good for: one feature with 4 to 10 tasks, when it need not be quick. Needs: tasks with files and check (`make-plan`).

## Fix

Your checks are red. It reads the output, repairs, runs them again.

- Give it one **kind** of red at a time: first the type check, then the tests
- 300 red tests: mostly one cause. Look at the first three yourself
- Stops when green, at the limit, or at three times the same problem

Not good for: a test that is wrong. It would bend the code to fit. So first ask: is the test right?

## Review

An independent reviewer reads the change against the goal. The builder answers. Until the reviewer finds nothing more that counts.

- The reviewer sees change and goal, and not the reasons of the builder
- Limit for what counts: breaks the goal, dangerous, will surely hurt. Otherwise, it never ends
- Two to three rounds are normal. At five, both mean different things: a person decides

## Metric

A number shall get better. Each round: an idea, change, measure. Better: keep. Worse: back. What was tried is written down, so that it is not tried again.

```
factory run metric --metric "node bench/size.js" --better lower --target 200 --protect "bench/*" --rounds 12
```

The command prints one number. It must be:

| | |
|---|---|
| Quick | Below a minute, otherwise the night is over after 20 tries |
| Steady | The same twice. For time: the median of several runs, nothing else on the computer |
| Honest | It measures what you want, and not something beside it |
| Protected | |

Plus the normal checks: they must stay green in each round.

For AI quality: the number comes from a test set, and a **second** set that the loop never sees decides at the end. Otherwise, it learns the questions by heart.

## Upkeep

Small things from the board with the word `upkeep`: update a package, repair a link, remove a warning. Each one small, with a check, as an own branch. Good for a quiet hour each week. No main versions, no clever rebuilding.

## Which one?

```
Is there a command that says good or bad?
  no  -> no loop
  yes -> Does it say yes/no?   red now -> Fix.   several tasks -> Story.   small things -> Upkeep
         Is it a number?       -> Metric
         Is it a judgement by reading? -> Review, with a limit
```

## Combining

Story, and for each task of high risk a review: the tool does that by itself. Metric, and afterwards a review of the result by a person: always.

## What to write into the goal

The loop gets one or two sentences from you. Good ones say what may **not** happen:

> "Make the first load smaller. All 11 tests stay green. No function may disappear, no new package. Prefer few larger steps that one can read to many small tricks."

Bad: "Optimize the page." Then you get shortened names and an unreadable file.

## How long?

| Loop | First try | If it goes well |
|---|---|---|
| Fix, Review | 3 rounds | 5 |
| Story | 2 tasks | The rest |
| Metric | 1 round, watched | 10 to 15, with a limit for time and money |
| Upkeep | 3 tasks | Weekly |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
