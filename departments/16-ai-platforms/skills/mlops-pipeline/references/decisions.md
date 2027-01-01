# MLOps decisions

## How much do I need?

| Models | Build |
|---|---|
| 1 to 2 | Git, a pipeline that you already have, MLflow, one table with results, a page for going back |
| 3 to 10 | A common template, registry, gates, watching as a template |
| More | Platform: SageMaker, Vertex AI or its successor, Azure ML, Databricks. With people for it |

The platform in which your **data** lie is mostly the right one.

## Batch or live?

| | |
|---|---|
| Batch: each night all customers, results into a table | Simple, cheap, easy to repair. **First ask if this does** |
| Live: answer in 50 ms | Needed if the input only exists now: fraud, search |
| Near: some minutes | Events into a queue, results into a table |

"Live" means: features live too. This is the larger part of the work.

## Which measure?

| Task | Not | But |
|---|---|---|
| Yes or no, seldom yes | Share of right ones | Precision and recall at the limit that is used. PR curve |
| Order (who first?) | | Share of hits among the first N, because only N can be called |
| Amount | Only the mean | Mean error in units, and the largest ones. Compared with "the same as last week" |
| Probability is used for calculating | | Is 70% really 70%? (calibration) |

And at the end one in money or hours. It is the one that the department understands.

The limit for yes and no comes from the costs: wrong yes 5, wrong no 200? Then ask early.

## How often learn again?

| | |
|---|---|
| The world is calm | Each quarter |
| Trade, fashion, food | Weekly to monthly |
| Somebody works against you (fraud) | As soon as the truth gets worse |

Look back: take the model of January, and measure it on February, March, April ... Where does the curve fall? That is your time.

## Feature store?

Yes if: several models need the same features, and live. No if: one team, batch. A table in the warehouse with date is a good feature store.

## Names in the registry

MLflow: names (aliases) such as `champion` instead of the old stages. With each version: commit, data, numbers of the test, card of the model, who said yes.

## Decisions about people

Credit, jobs, insurance, health: in the EU high risk by the AI Act, with duties for data, documentation, human oversight and logs. The dates when they begin were moved and may move again: look at the page. Ask before you build. Explanation for each single decision, a person who can change it, and a comparison of groups are needed in any case.

## Checked

Checked on 2027-01-01: [MLflow](https://mlflow.org/docs/latest/), [its registry](https://mlflow.org/docs/latest/ml/model-registry/), [EU AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
