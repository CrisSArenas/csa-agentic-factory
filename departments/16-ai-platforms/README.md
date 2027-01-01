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

Agents: `ai-platform-lead`, `claude-platform-specialist`, `openai-platform-specialist`, `cloud-ai-specialist`, `open-model-specialist`, `model-serving-specialist`, `agent-framework-specialist`, `mlops-specialist`.

Prompts, search and tests live in [03 AI engineering](../03-ai-engineering/README.md). Protection against attacks lives in [05 AI security](../05-ai-security/README.md).

## Scripts

Plain Python without extra packages. They only read files and calculate:

| Script | Question |
|---|---|
| `gpu_fit.py` | Does this model fit on this card, and for how many users? |
| `usage_report.py` | Which team spends how much, and how much comes from the cache? |

## Install only this department

In Claude Code:

```
/plugin install csa-ai-platforms --marketplace CrisSArenas/csa-agentic-factory
```

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
