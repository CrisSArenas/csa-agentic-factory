---
name: experiment-tracking
description: "Runs many trials so that something is learned and can be repeated: a question with a limit before each run, one change at a time, fixed data and cases, a record that also holds the failures, a repeat of the winner and a rule for stopping. Use when trying more than three versions of a prompt, model, search or training, when nobody knows which setting gave the best score, or when results cannot be repeated."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Experiment tracking

After two weeks of trying, most teams have a good number and no idea where it comes from. Data had changed in between, two things were altered at once, and the file is called `final_v3_really`. Then one begins anew. Writing down takes one minute for each run. It is the difference between searching and wandering about.

## When to use

- More than three versions of anything are tried
- "Which setting was the 91%?"
- Somebody else gets another result
- Trials go on and on, and nobody decides

How to judge a result: `evals`. Training: `fine-tuning`. Letting an agent improve in a loop: `run-loop`. In production: `mlops-pipeline`.

## Safety first

Calculate before: runs x price, and hours on the card. A limit for the whole series. Large series and real data need a yes.

## Steps

### 1. The question

"Does re-ranking raise recall@5 by at least 5 points, below 300 ms?" Not: "try re-ranking". With it, the run can **fail**, and that is an answer.

### 2. Hold fixed what does not belong to it

Version of data, cases, judge, model (exact name), rest of the settings. Write them down.

### 3. Baseline

The simplest thing, and the present thing. Run today, and not copied from last month.

### 4. One change

For each run. Two at once only on purpose, in a plan that separates them again: [plans](references/plans.md).

### 5. Write down, also the bad ones

```
run | question | changed | code | data | cases | score (spread) | price | keep | learned
```

By a program, and not by hand. [Record](references/record.md).

### 6. Look at the results, and not only the number

Ten outputs. What has become different?

### 7. One sentence

"Re-ranking helps for long questions, +9, and not for short ones." Without this sentence, the run was for nothing.

### 8. Repeat the winner

Other random start, or a new day. And on the hidden pile, **once**. The best of 20 was partly lucky.

### 9. Stop

If the question is answered. If three runs in a row bring nothing. If the budget is used up. If what is still possible is no longer worth it.

### 10. Hand over

One page: question, result, best settings, command, what did **not** work.

## Done when

- Each number in the report leads to one run, with code, data, settings
- The winner was repeated, by somebody else if possible
- Failures are in the list
- There is a decision, and not only a table

## Common mistakes

- Only the good runs are noted.
- Changed five things, +4 points, and nobody knows which.
- The cases were improved in between, and old numbers stand beside new ones.
- "One more run", for three weeks.
- 20 versions tried on the test pile, and the best number reported.

## Files

| Open | When |
|---|---|
| [references/record.md](references/record.md) | What is stored, where, how |
| [references/plans.md](references/plans.md) | Order, several changes, searching settings |
| [references/failures.md](references/failures.md) | Cannot be repeated, goes round in circles |
| [references/example.md](references/example.md) | 23 runs for a search |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
