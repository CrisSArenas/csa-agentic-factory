---
name: mlops-pipeline
description: "Brings own machine learning models into production and keeps them good: data versions, repeatable training, experiment tracking, registry, release with comparison, monitoring for drift, retraining and rollback, with MLflow, SageMaker, Vertex AI, Azure ML, Databricks or plain tools. Use when a notebook must become a service, a model got worse, nobody can reproduce a result, or planning feature stores and retraining."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# MLOps pipeline

A normal program stays as it is. A model gets old, because the world goes on. So three questions must always have an answer: with **which data and code** was this model made, how good is it **today**, and how do we get back to the one before? If all three can be answered in five minutes, the rest is a matter of taste.

## When to use

- A notebook should become a service
- "The model was better in spring"
- Nobody can make the result again
- Releasing, comparing, taking back models
- For own models with numbers (prices, churn, fraud). For language models by API: `evals`, `rollout`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Looking at data and results, training small in a test place | Training with a price above the agreed limit |
| | A new model for real users. Decisions about people: with the responsible person, in writing |

Data of people: purpose, legal reason, time of deletion, before the first training.

## Steps

### 1. What is decided with it?

What does somebody do with the number? What does a wrong "yes" cost, and a wrong "no"? What do we do today without a model? This old way is the **mark** that must be beaten.

### 2. Is a model needed?

First a rule of three lines, then a simple model. Tables: gradient boosted trees (LightGBM, XGBoost) are mostly the best. A large net only if a test shows it.

### 3. Data with a date

For each row: what did we know **at that moment**? Nothing from after it. That is the most frequent mistake, and it gives wonderful wrong results. Training data gets a version that cannot be changed: snapshot of the table, or a path with a date, plus a checksum.

### 4. Split by time

Learn on January to September, choose on October, test on November and December. And the same customer never on both sides. The last part is looked at **once**.

### 5. Training is a command

```
train --data s3://.../2026-04-01 --config configs/churn.yaml --seed 7
```

Same image, fixed versions, in the pipeline. The notebook is for thinking, and not for making models.

### 6. Write everything down

For each run: commit, version of data, settings, numbers, pictures, duration, price, who. MLflow or what your platform has.

### 7. A gate, and not a feeling

A candidate may go on only if: better than today's by X on the test, **not worse in any group** (country, new customers, sex where allowed), quick enough, and a second person has looked.

### 8. Release beside the old one

Silent first: both calculate, only the old one counts. Compare for a week. Then 10%, then all. The registry has names such as `champion` and `challenger`, and the service loads by name. Going back = changing the name.

### 9. The same features

Training and service must calculate in the **same** way. One library for both, or a feature store if several models share them. Test: 1,000 rows through both ways, equal to the last digit.

### 10. Watch

| | How quickly |
|---|---|
| Does it answer, how quick, errors | At once |
| Input: missing values, new values, other distribution | Daily |
| Output: distribution of the results | Daily |
| **Truth**: was it right? | When it is known, after days or months |

An alarm for data is a question. An alarm for truth is a reason.

### 11. Learn again

By time (monthly) or when the truth gets worse. By itself through the same gate. Never directly into production.

## Done when

- Somebody else makes the model of March again, with the same numbers
- Going back was tried, and takes minutes
- The mark of the old way, without a model, stands beside each result
- An alarm came when a column was emptied on purpose

## Common mistakes

- 99% right, and 99% of cases are "no".
- Knowing the future by mistake: "date of termination" as an input for terminations.
- A feature store for one model.
- Retraining each night, without a gate.
- Watching 300 distributions, and nobody knows what follows from them.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Tools, batch or live, measures, retraining |
| [references/failures.md](references/failures.md) | It got worse, other numbers than in the notebook |
| [references/example.md](references/example.md) | Spoiled milk: 31% became 12% |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
