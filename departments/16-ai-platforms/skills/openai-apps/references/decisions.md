# OpenAI decisions

## Which model?

State of 2027-01-01, from the [page of models](https://developers.openai.com/api/docs/models). It changes every few months. Look there before you write a name.

| Model | ID | Price in / out for a million tokens | Begin with it for |
|---|---|---|---|
| GPT-6.3 Astra | `gpt-6.3-astra` | 8 / 40 USD | The most difficult work |
| GPT-6.2 Sol | `gpt-6.2-sol` | 2 / 10 | The normal case |
| GPT-6.1 Terra | `gpt-6.1-terra` | 1 / 5 | Quick and cheaper |
| GPT-6 Luna | `gpt-6-luna` | 0.10 / 0.50 | Large amounts, simple tasks |

All four: about a million tokens of room, 128,000 in the answer, effort from `low` to `max`. Terra and Luna also have `none`.

Effort: low for sorting, medium for normal, high and above only with a test that shows the gain. "Thinking" is paid as output, and you don't see it.

## Responses or Chat Completions?

| | Responses | Chat Completions |
|---|---|---|
| New functions | First or only here | Later or never |
| Built-in tools: web search, files, computer, MCP | Yes | Hardly |
| Keeps thinking between steps | Yes | No |
| Other providers speak it | Some | Almost all |
| Stores by default | Yes | Depends on the project |

If your code must run with several providers: put a thin layer of your own between, or a gateway. Do not choose the old door only because of that.

## Built-in tools, or own ones?

| | Good | Look at |
|---|---|---|
| Web search | Quick, with sources | Price for each call. Foreign text: danger of orders inside |
| File search | RAG in an hour | Little control. When quality matters: `rag` |
| Computer use | Programs without an API | Own, closed environment. A person approves |
| MCP | Many tools of others | Trust in each server. `allowed_tools`, approval |
| Own functions | Full control | Your work |

## Agents SDK, or own loop?

The SDK brings: loop, handing over between agents, guardrails, sessions, tracing. Good from about three tools and two roles on. For one agent with two functions, the twenty lines above are clearer. Tracing sends contents to OpenAI by default: decide about it.

## Where do the data go?

| Question | State on the day of checking |
|---|---|
| Used for training? | No, for data by the API, if you do not agree to it |
| Kept? | Logs against misuse, up to 30 days as a rule |
| Stored answers | As long as you store them. `store=False` |
| Less | Zero data retention: by request, not for all functions |
| Place | Regions for data can be chosen for a project. Price and functions differ |

Before customers' data flow: contract for processing, list of functions that store, region. These lines are no legal advice.

## Cache

Equal beginning, from 1,024 tokens on with the newer models. Price for it is much lower (up to 95% less). `prompt_cache_key` keeps similar calls together. How long: depends on the model and the setting. Newer models may charge for writing: look at the page.

## Batch

Half the price, ready within 24 hours, own limits. `custom_id`, because the order is not kept. What is not ready in time is not charged, and must be sent again.

## Checked

Checked on 2027-01-01: [models](https://developers.openai.com/api/docs/models), [from Chat Completions to Responses](https://developers.openai.com/api/docs/guides/migrate-to-responses), [retirements](https://developers.openai.com/api/docs/deprecations), [cache](https://developers.openai.com/api/docs/guides/prompt-caching), [structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs), [batch](https://developers.openai.com/api/docs/guides/batch), [your data](https://developers.openai.com/api/docs/guides/your-data), [Agents SDK](https://openai.github.io/openai-agents-python/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
