# AI gateway decisions

## Which one?

| | For | Look at |
|---|---|---|
| None | One or two programs | Limits at the maker, one project for each program |
| Of the cloud (Bedrock, Foundry, Google Cloud, with the API gateway of the cloud) | All models come from there | Mostly only its models |
| LiteLLM, by yourself | Several makers, full control, in your house | You run it: updates, database. It was the target of attacks: fix the version, read the notices |
| As a service (Cloudflare AI Gateway, Portkey, Vercel AI Gateway, OpenRouter and others) | Quick start | One more who sees all texts. Contract |
| Kong, Envoy AI Gateway and similar | The team already has it | |
| Own small one | Only keys, limits, log for two makers. 300 lines | It grows. Stop in time |

Questions: streaming? Original forms without translating? Limits in **money** that stop? OpenTelemetry? What does it do if its database is down?

## In one place, or a library in each program?

A library (common package) is quick and has no single point for faults. But: keys are everywhere, and limits across programs do not work. Up to three programs of one team: library. More: gateway.

## Routing by difficulty?

"An AI decides which model is enough." Sounds good, and is mostly not worth it: a wrong decision costs more than it saves, and the cache of both models is lost. Better: each **task** has its model, chosen by a test. See the example in `claude-apps`.

## Which cache?

| | |
|---|---|
| Of the maker, for equal beginnings | **Yes.** The gateway must not disturb it: change nothing at the front, same conversation to the same maker |
| Exactly equal request | Sometimes: classification, embeddings. Key: everything, **plus the customer** |
| By similar meaning | Mostly no. "Cancel my order" and "don't cancel my order" are near to each other |

## Limits

| For | Start |
|---|---|
| Person, trying out | 5 a day |
| Program in test | 20 a day |
| Production | Three times of the normal day, message at two times |
| Agent, one run | Own limit for each run, in addition |

The stop is approximate: what is running goes on. So leave air below the real pain. And a hard limit at the maker as a second net.

## Who may decide what?

| | |
|---|---|
| Platform team | Door, makers, rules for data, prices |
| Team of a program | Its name, model behind it (from the list), its tests |
| Owner of the money | Limits |
| Person for data protection | Which class of data to whom |

## Checked

Checked on 2027-01-01: [LiteLLM](https://docs.litellm.ai/docs/simple_proxy). Prices of models: [Claude](https://platform.claude.com/docs/en/about-claude/models/overview), [OpenAI](https://developers.openai.com/api/docs/models), [Gemini](https://ai.google.dev/gemini-api/docs/models).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
