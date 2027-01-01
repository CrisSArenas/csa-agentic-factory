# Claude decisions

## Which model?

State of 2027-01-01. This table gets old quickly: open the [page of models](https://platform.claude.com/docs/en/about-claude/models/overview), or ask the API (`client.models.list()`).

| Model | ID | Price in / out for a million tokens | Begin with it for |
|---|---|---|---|
| Fable 5.2 | `claude-fable-5-2` | 8 / 40 USD | The most difficult work, long agents |
| **Opus 5.6** | `claude-opus-5-6` | 4 / 20 | Agents, code, difficult questions |
| **Sonnet 5.6** | `claude-sonnet-5-6` | 2 / 10 | Many normal tasks |
| **Haiku 5.5** | `claude-haiku-5-5` | 0.10 / 0.50, up to 100,000 tokens of input. Above: 0.50 / 2.50 | Sorting, extracting, large amounts |

All have room for a million tokens, and up to 128,000 in the answer. Some of them keep data for 30 days as a rule. If your company needs "nothing is kept", read the conditions of the model before you choose.

The way: strongest model -> test is good -> go down step by step until the test gets worse -> one step up.

## Effort

`output_config={"effort": ...}` with `low`, `medium`, `high`, `xhigh`, `max`. It decides how much the model thinks, and with it price and time. On the newest Opus, Sonnet and Haiku the default is `medium`. Set it always by yourself, for each task:

| Task | Begin with |
|---|---|
| Sorting, extracting | low |
| Chat, normal questions | low or medium |
| Code, agents | medium or high |
| Very difficult, no hurry | xhigh. `max` only if a test shows the gain |

First try a strong model with low effort, before you build a chain of several models.

Thinking itself: leave the field away, or `{"type": "adaptive"}`. On the newest models it cannot be switched off.

## Tool runner, own loop, Managed Agents, Agent SDK?

| | Loop | Machine for the tools | For |
|---|---|---|---|
| Tool runner in the SDK | SDK | Yours | The normal case for own tools |
| Own loop | You | Yours | Approval by people, special flows |
| Managed Agents | Anthropic | Anthropic, or yours | Long work, files, plans by time. Beta, price for the time too, history is kept |
| Agent SDK | The engine of Claude Code | Yours | Work on files and code |

## Cache: for how long?

| Pause between calls with the same beginning | Take |
|---|---|
| Below 5 minutes | Normal: writing costs 1.25 times, each reading renews it |
| 5 to 60 minutes | `ttl: "1h"`: writing costs 2 times |
| Longer | None |

Reading costs a tenth or less of the normal price. Smallest size: 512 to 4,096 tokens, depending on the model. At most four marks. The simplest way: one `cache_control` at the top of the request.

## Long conversations

| Way | |
|---|---|
| Clean: fewer and shorter tool results | First |
| Remove old tool results by the API (context editing, beta) | Agents with many tools |
| Compaction on the server (beta): old part becomes a summary | Long conversations. Give back the **complete** content, not only the text |
| Notes outside (memory tool, files) | Over days |

Blocks with thinking go back **unchanged**. Who changes the history by themselves gets errors or a worse answer on the newest models.

## Direct, or through a cloud?

Claude is available directly, and through AWS, Google Cloud and Microsoft Foundry. Reasons for a cloud: contract, login, place of the data. Price for it: some functions come later or not at all. Look at the table of the functions **before**. Each has its own client in the SDK.

## Checked

Checked on 2027-01-01: [models](https://platform.claude.com/docs/en/about-claude/models/overview), [cache](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), [tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview), [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs), [Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview), [Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
