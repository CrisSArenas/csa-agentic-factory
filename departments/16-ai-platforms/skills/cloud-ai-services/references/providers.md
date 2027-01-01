# The three side by side

## Words

| Thing | Amazon Bedrock | Microsoft Foundry | Google Cloud |
|---|---|---|---|
| Name earlier | | Azure OpenAI, Azure AI Foundry | Vertex AI. The pages now say "Gemini platform" |
| What you call | Model or inference profile | **Deployment**, with a name of your own | Model in a project and place |
| One form for all | Converse. Plus the APIs of the makers | OpenAI v1, and the APIs of the makers | Gen AI SDK for Gemini. Makers with their own |
| Login | IAM role | Entra ID, managed identity | Service account |
| Place | Region, geography, global | Standard (region), data zone, global | Region, multi-region, global |
| Limits | Tokens and requests by minute, for account and region | Tokens by minute, shared out to deployments, for subscription and region | Shared capacity, with steps by spending |
| Reserve | Provisioned Throughput, service tiers | Provisioned (PTU) | Provisioned Throughput |
| Filters | Guardrails, you build them | Content filters, **on** by default | Safety settings |
| Agents | AgentCore | Agent Service | Agent engine, ADK |

## Bedrock

- Most newer models can only be called by an **inference profile** (`eu.`, `us.`, `global.` in front). The role needs rights for the profile **and** for the models in all its regions. Forgotten: `AccessDenied` only sometimes.
- `max_tokens` is subtracted from the limit at the start, and what is not used comes back later. For some models, output counts several times.
- Log of calls is off. If on: into your S3 or CloudWatch. With contents!
- Models have a state: active, legacy, end. Look at the page for dates.

## Foundry

- First a deployment, then calls. The name of the deployment is free: do not name it like the version, or it will lie one day.
- Each deployment gets a part of the limit of the region. Three deployments of 30% each: nobody has enough. Look at the sharing.
- Update of the version: by itself, or not. For important things: not, and with a date in the calendar. Released models: notice of 60 days. Previews: 15 days.
- The content filter answers with 400 and `content_filter`. Changing it needs a reason, and partly a request.
- Keys can be switched off (`disableLocalAuth`). Role: `Cognitive Services OpenAI User`, or the newer ones of Foundry.
- Logs against misuse: people may look in certain cases. Exception by request.

## Google Cloud

- Paying as you go runs on **shared** capacity. 429 does not mean that you did something wrong. It means that all are busy. Repeat with pauses. Steady need: Provisioned Throughput.
- Global endpoint: fewest 429, no promise about the place.
- Gemini remembers inputs for a short time in memory to be quicker. If nothing may be kept: this must be switched off for the project.
- Two doors for Gemini: the developer API with a key, and Google Cloud with login. Different contracts. For companies, the second one.
- Claude and other makers: in the same place, with own limits and own regions.

## Questions before customers' data flow

1. Kind of endpoint and its places, as a list
2. Who stores what, for how long? Answers, files, logs, cache
3. Can people of the provider see something?
4. Is it used for training? (For all three: no, by their terms, without your consent)
5. Is the contract for processing signed, with the list of sub-suppliers?
6. What about the makers of the models? Do they get something?

Each answer with a link and a date, in one document. The person for data protection decides. This page is no legal advice.

## Checked

Checked on 2027-01-01: [Bedrock: protection of data](https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html), [Bedrock: counting tokens](https://docs.aws.amazon.com/bedrock/latest/userguide/quotas-token-burndown.html), [Bedrock: life of models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html), [Converse](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html), [Foundry: data](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy), [Foundry: retirements](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirements), [Foundry: limits](https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits), [Google Cloud: nothing kept](https://cloud.google.com/vertex-ai/generative-ai/docs/vertex-ai-zero-data-retention), [Google Cloud: shared capacity](https://cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
