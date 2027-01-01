# Cloud AI decisions

## Direct at the maker, or through a cloud?

| | Direct | Cloud |
|---|---|---|
| New models and functions | On the first day | Same day to months later, some never |
| Contract, bill, login | One more | Already there |
| Place of the data | Some choices | Many, and written in your cloud contract |
| Private network | Seldom | Yes |
| Several makers | One contract each | Behind one door |
| Support | By the people who make the model | By the cloud |
| Price | Base | Mostly the same by token. Differences for regions |

Small product, no strict rules: direct. Company with data rules: cloud. Both is possible: trying directly, production in the cloud. But then test in the cloud too. Same model, other version of the API.

## Which cloud?

The one in which your data and your people are. Exceptions: a certain model exists only in one of them, or the needed region does not have it. Look at the table of models **by region**: not every model is everywhere.

## Pay by token, or reserve?

```
reserved pays off if:  hours used x amount at list price  >  price of the reservation
```

| Situation | |
|---|---|
| Uneven, starting | By token |
| Even, day and night, large | Reserved, for the **lowest** constant part. Peaks by token |
| Answer time must be steady | Reserved, or a service class with priority |
| Not urgent | Batch, half the price mostly |

Before signing for months: what if the model is replaced by a better one? Is the reservation bound to a model or a maker?

## Agent services of the clouds

Bedrock AgentCore, Foundry Agent Service, the agent engine of Google: place to run, memory, identity, tools, tracing for agents, also for your own frameworks. Good if the identity of the **user** must go through to tools, and nobody wants to run it. Be careful with things that only work there. Keep your tools behind MCP or plain functions, and your prompts in git. `agent-frameworks`.

## Ready-made search (knowledge bases)?

Quick for a start. Questions before you stay: can I see and change how texts are cut? Do rights of the user count in the search? What does the store cost when nobody asks? Then `rag`.

## Who may use which model?

A short list, decided by a few people: model, kind of endpoint, data class. Everything else is refused by policy. And a quick way for new ones, otherwise people use their private account.

## Checked

Checked on 2027-01-01: [Bedrock: places for calculating](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html), [Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html), [Foundry: kinds of deployment](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/deployment-types), [Google Cloud: places](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/locations).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
