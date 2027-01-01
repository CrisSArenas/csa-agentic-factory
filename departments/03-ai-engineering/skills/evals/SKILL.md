---
name: evals
description: "Measures whether an AI feature is good enough and whether a change really helped: a decision written first, real cases, fitting graders, a baseline, repeated runs, honest error bars and reading the failures. Use before saying a prompt, model, search or agent is better, before launch, when quality complaints come, to build a test set, to check a model used as judge, or to catch a regression after an update."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Evals

With AI, one always finds three examples on which the new version is better. And three on which it is worse. Without measuring, the one who talks loudest wins. An eval is a collection of real cases, a rule for what is right, and a limit that was written down **before** the run. The hardest part is not the tool, it is to say what "good" is. Whoever has done that work is often half finished with the product.

## When to use

- You want to say "this one is better"
- Before launch, and after each change of prompt, model, search, tools
- Complaints, and nobody knows how frequent it is
- A model judges, and you do not know if it judges well

For security: `injection-test`, `ai-redteam`. Many trials in a row: `experiment-tracking`. Traces of agents: `agent-tracing`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Writing cases, small runs | Runs with noticeable costs: cases x repeats x price, calculated before |
| | Real texts of customers in cases, or to a new provider |

Cases must not trigger real actions. Tools in the eval are replaced.

## Steps

### 1. The decision

"We switch if at least 90% of refund cases are right, **no** case promises money wrongly, and the price stays below 0.02." Before the run.

### 2. Cases from life

Begin with 30 to 50: from support, logs, people who know the work. Frequent, difficult, strange, hostile, and some where the right answer is "I do not know". Write where each one is from. [Cases](references/cases.md).

### 3. What is right?

Two people who know the work judge 20 answers, independent of each other. Do they agree? If not, no model can do it either. Talk first, write the rule.

### 4. Grader

The first one that fits: exact comparison -> code -> model as a judge -> person. Several small questions (yes or no) instead of one grade from 1 to 10. [Graders](references/graders.md).

### 5. Is the grader good?

Give it known right and known wrong answers. And "nothing", and "I agree with everything". It must fail those.

### 6. Baseline

The present version, or the simplest thing: one sentence as a prompt. Without it, 84% says nothing.

### 7. Run

Each case three times or more: same input, different answers. Settings written down: model with its exact name, prompt version, date.

### 8. Luck or progress?

Compare **case by case**. How many became better, how many worse? 24 against 26 of 30 is luck. Calculating: [numbers](references/numbers.md).

### 9. Read

All failures, and 10 good ones. In groups: why? The largest group is the next task. Often one finds: the case was wrong.

### 10. Keep it alive

Each real fault from production becomes a case. Keep a part hidden, which nobody uses for improving.

## Done when

- Limit, baseline, result, spread, costs stand on one page
- The grader agrees with people in at least nine of ten cases, **measured**
- All failures were read and grouped
- One command repeats it

## Common mistakes

- Cases that the author invented at the desk. All easy, all polite.
- The limit is set after looking at the result.
- One average hides that the most important group became worse.
- The judge prefers long answers, and nobody has noticed.
- Improved on the same 30 cases until all of them fit.

## Files

| Open | When |
|---|---|
| [references/cases.md](references/cases.md) | Collecting, mixing, hiding, keeping |
| [references/graders.md](references/graders.md) | Code, model as judge, people |
| [references/numbers.md](references/numbers.md) | How many cases, luck, rare bad things |
| [references/failures.md](references/failures.md) | The eval says good, and the users say bad |
| [references/example.md](references/example.md) | Two prompts for support mails |
| [scripts/compare_runs.py](scripts/compare_runs.py) | Compares two runs case by case |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
