# 16 AI platforms

Building with Claude, OpenAI, the AI services of the clouds, and open models. What is written here about models has a date. The test with your own tasks decides, and not a ranking.

**Something is broken right now?** Errors with Claude: `claude-apps`. With OpenAI: `openai-apps`. 429 in a cloud: `cloud-ai-services`. Own server slow: `model-serving`.

| You want to | Use |
|---|---|
| Build on the Claude API | `claude-apps` |
| Build on the OpenAI API | `openai-apps` |
| Use models through Bedrock, Foundry or Google Cloud | `cloud-ai-services` |
| Choose and check an open model | `open-models` |
| Run a model for many users | `model-serving` |
| Know which GPU, how many, and if it is worth it | `gpu-planning` |
| Decide about agent frameworks | `agent-frameworks` |
| Bring your own trained model into production | `mlops-pipeline` |
| Put one controlled door in front of all models | `ai-gateway` |
| Listen, speak, read papers and pictures | `voice-and-vision` |

## Start here

Copy one of these, and replace the words in CAPITALS:

> Use the claude-apps skill. We get error 400 since we changed the model.

> Use the openai-apps skill. Move this old code to the present interface.

> Use the gpu-planning skill. Does MODEL fit on CARD for HOW MANY users, and would an API be cheaper?

> Use the agent-frameworks skill. Do we need a framework at all? Here is what is missing.

## The agents

| Agent | Job |
|---|---|
| `ai-platform-lead` | Decides which AI platform, model class and way of running fits a product, and splits the work between the platform specialists. |
| `agent-framework-specialist` | Builds agents that survive restarts, wait for approvals and can be understood, with or without a framework. |
| `claude-platform-specialist` | Builds, migrates and repairs applications on the Claude API and its agent products. |
| `cloud-ai-specialist` | Runs AI models through Amazon Bedrock, Microsoft Foundry and Google Cloud with the right data location, rights, limits and cost. |
| `mlops-specialist` | Brings own machine learning models into production and keeps them right: leak checks, time-based tests, repeatable training, registry, gated release, drift and truth monitoring, rollback. |
| `model-serving-specialist` | Runs language models on own or rented GPUs for many users: sizing, vLLM or SGLang settings, batching, prefix cache, limits, scaling, updates, monitoring and cost for each million tokens. |
| `open-model-specialist` | Finds and checks open-weight models for a task: license, origin, file safety, languages, size, quantization, chat template and a separate blind test. |
| `openai-platform-specialist` | Builds, migrates and repairs applications on the OpenAI API. |

Prompts, search and tests live in [03 AI engineering](../03-ai-engineering/README.md). Protection against attacks lives in [05 AI security](../05-ai-security/README.md).

## Scripts

Plain Python without extra packages. They only read files and calculate:

| Script | Question |
|---|---|
| `gpu_fit.py` | Does this model fit on this card, and for how many users? |
| `usage_report.py` | Which team spends how much, and how much comes from the cache? |

## Forms to fill in

In the folder `assets` of each skill:

| Form | Skill |
|---|---|
| `MODEL-CARD.md` | `open-models` |

## Install only this department

In Claude Code:

```
/plugin install csa-ai-platforms --marketplace CrisSArenas/csa-agentic-factory
```

---

© 2026 [Cristian Arenas](https://github.com/CrisSArenas) · [Apache-2.0](https://github.com/CrisSArenas/csa-agentic-factory/blob/main/LICENSE)
