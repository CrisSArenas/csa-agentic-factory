---
name: cloud-ai-services
description: "Uses AI models through Amazon Bedrock, Microsoft Foundry and Google Cloud: choosing the service, data location, identity without keys, quotas, throttling, reserved capacity, model retirements, private access and cost. Use for Bedrock ThrottlingException, 429 in Foundry or Azure OpenAI, inference profiles, deployment types, data residency questions, Vertex AI or Gemini platform setup, or deciding between a model provider and a cloud."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Cloud AI services

The same model behind another door. A cloud adds what companies need: one contract, login without keys, logs, private network, a place for the data. It takes away something too: new functions come later, and limits work differently. So decide by contract, data and limits, and not by the list of models.

## When to use

- "Directly at the provider, or through our cloud?"
- Setting up Bedrock, Foundry, or Google Cloud for a product
- 429, `ThrottlingException`, `RESOURCE_EXHAUSTED`
- "Where are our prompts processed?"
- Reserved capacity, retirements, private access
- For the code itself: `claude-apps`, `openai-apps`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading, comparing, calls with invented data in a test account | Switching on a model with terms of its maker |
| | Real data, before place and storing are settled |
| | **Reserved capacity.** It costs by the hour, for months, also unused |

## Steps

### 1. Three questions decide

1. Where may the data be processed? Country, region, continent, anywhere
2. Which functions are needed? Cache, batch, tools on the server, files, agents
3. Who already has a contract with whom?

Table in [decisions](references/decisions.md). If all three are open: take the cloud in which your data already lie.

### 2. Read the place exactly

The most frequent mistake: "We chose Frankfurt, so it stays in Frankfurt." The **kind** of endpoint decides:

| Kind | May be calculated in |
|---|---|
| Regional | This region or geography |
| Geography (EU, US), data zone | Any region in it |
| Global | The world |

Global is cheaper and has more room. Write down which one, and prevent the others by policy.

### 3. Login without keys

Role, managed identity, attached service account. Key access off where it is possible. Rights only for the models that are allowed. See `cloud-identity`.

### 4. A call

```python
import boto3
client = boto3.client("bedrock-runtime", region_name="eu-central-1")
answer = client.converse(
    modelId=settings.MODEL_PROFILE,          # an inference profile, from the settings
    system=[{"text": RULES}],
    messages=[{"role": "user", "content": [{"text": question}]}],
    inferenceConfig={"maxTokens": 1500},
)
if answer["stopReason"] != "end_turn":
    raise NoAnswer(answer["stopReason"])
text = "".join(b.get("text", "") for b in answer["output"]["message"]["content"])
```

`converse` has one form for all models. What a provider has newly invented mostly needs his own client.

### 5. Calculate the limits

Tokens each minute and requests each minute, for a model, region and account. Be careful: `max_tokens` is often counted **at the start**, also if the answer is short. 20 calls with `max_tokens=32000` are 640,000 tokens, before one word was written. Set it near to what you need.

### 6. Plan for 429

Growing pauses, other region within the allowed area, a second model. Work that is not urgent: batch. Then ask for more. Then reserved capacity, if the calculation is right.

### 7. Write down who called

Number for the project, tokens, model, duration. Complete prompts only if they are needed, with a time limit, encrypted and few readers. In most clouds, this is **off** at first, or goes to you, and not to the maker.

### 8. Filters

Each cloud has its own (guardrails, content filters). They find some things, and hit harmless ones too. Test with your own texts, also with medical and legal ones. They replace no rights and no checks.

### 9. Calendar of retirements

Each cloud has its own dates, and they are different from those of the maker. Alarm 90 days before. Keep "upgrade by itself" off for important things.

### 10. Prove it

- A call from outside of the network: refused
- A call with another model or region: refused by policy
- 429 simulated: the program goes on
- The log shows project, tokens, price of a day

## Done when

- One page: service, kind of endpoint, region, what is stored where, for how long, who may
- No key in any setting
- Limits are above the busiest minute, with 50% air
- The four tests have results

## Common mistakes

- Comparing the price by token, and forgetting reserved capacity, logs, network.
- A new function in the blog of the maker, and it does not exist in the cloud.
- Each team makes its own account for AI.
- `max_tokens` at the highest value "to be safe".
- Preview models in production.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Direct or cloud, which one, capacity, agents |
| [references/providers.md](references/providers.md) | Bedrock, Foundry, Google Cloud side by side |
| [references/failures.md](references/failures.md) | 429, refused, region, filters |
| [references/example.md](references/example.md) | An insurance company and the word "EU" |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
