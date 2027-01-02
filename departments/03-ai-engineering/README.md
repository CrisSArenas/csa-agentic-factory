# 03 AI engineering

Builds product features that use AI, and proves they are good enough.

| You want to | Use |
|---|---|
| Pick a model | `model-choice` |
| Write a prompt | `prompt-design` |
| Answer from documents | `rag` |
| Know if it is good | `evals` |
| Train a model | `fine-tuning`, `experiment-tracking` |
| Spend less | `ai-cost` |
| Stop bad output | `output-guardrails` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the evals skill. We want to know if the new prompt is better. Here are ten real cases.

> Use the rag skill. Our assistant gives wrong answers about WHAT. Measure the search before you touch the prompt.

> Use the model-choice skill for TASK. Data must stay in WHERE. We can pay HOW MUCH for a result.

> Use the ai-cost skill. The bill went from X to Y. Where does it go?

## The agents

| Agent | Job |
|---|---|
| `ai-lead` | Decides whether a feature needs AI, chooses the simplest form that meets a written quality limit, and splits the work between prompts, search, evals, training and guardrails. |
| `eval-engineer` | Builds test sets and graders that people can trust, compares versions case by case, separates luck from progress and turns production faults into cases. |
| `ml-engineer` | Builds, trains and checks models with data: simple baselines first, splits without leaks, honest metrics, fine-tuning when a prompt is not enough, repeatable runs and watching after launch. |
| `prompt-engineer` | Writes, repairs and shortens prompts with real cases, one measured change at a time, and moves them safely between models. |
| `rag-builder` | Builds and repairs answers from documents: cleans and cuts sources, measures search and answering apart, adds keywords, meaning and re-ranking only when they pay, enforces access rights in the search, and keeps the index fresh. |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `RESULT.md` | `evals` |
| `RUNS.csv` | `experiment-tracking` |
| `COMPARE.md` | `model-choice` |

## Install only this department

In Claude Code:

```
/plugin install csa-ai-engineering --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
