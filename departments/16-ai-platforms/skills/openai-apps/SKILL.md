---
name: openai-apps
description: "Builds and repairs applications on the OpenAI API: Responses API, model and reasoning effort, tools, structured outputs, caching, conversation state, batches, Agents SDK, realtime, retirements and cost. Use when code imports openai, for moving from Chat Completions or the Assistants API, parameter errors after a model change, retired models, function calling loops, refusals, 429 errors, or questions about stored data."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# OpenAI applications

The platform moves quickly: models are retired with a date, and the recommended door has changed from Chat Completions to **Responses**. So a good application here has two properties: the model stands in one place of the settings, and a test set tells within an hour if the next one is good enough.

## When to use

- New feature or agent on the OpenAI API
- Old code: Chat Completions, Assistants, retired models
- Tools, structured answers, state, caching, batches
- "Does OpenAI keep our data?"
- For prompts: `prompt-design`. For quality: `evals`. For speech in depth: `voice-and-vision`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Writing code, reading official pages | Many calls that cost money. First say how much |
| Trying with a few calls in a test project | Real customer data, before the question of storing is answered |

Each environment its own project, with its own key and a limit. No key in browser or app. For realtime in the browser, the server makes a short token.

## Steps

### 1. Which door?

| You want | Take |
|---|---|
| Anything new | Responses API |
| Old code that works | Chat Completions is still supported. Move when you touch it |
| Agents with several roles, handing over, tracing | Agents SDK on top of Responses |
| Speaking, live | Realtime API |
| Large amounts, not urgent | Batch API |
| The Assistants API | It is gone. Move to Responses |

### 2. Write the call

```python
from openai import OpenAI
from pydantic import BaseModel

class Ticket(BaseModel):
    topic: str
    urgent: bool

client = OpenAI()
answer = client.responses.parse(
    model=settings.MODEL,
    reasoning={"effort": "low"},
    instructions=RULES,
    input=f"<mail>{mail}</mail>",
    text_format=Ticket,
    max_output_tokens=4000,
    store=False,
)
if answer.status != "completed":
    raise NoAnswer(answer.status, answer.incomplete_details)
ticket = answer.output_parsed          # None, if the model refused
```

### 3. Decide about storing

Responses stores answers **by default**. `store=False` if you don't need it. Then for a model that thinks, in a conversation: `include=["reasoning.encrypted_content"]`, and give these parts back. Write the decision down, with the person for data protection.

### 4. State: who holds it?

| Way | |
|---|---|
| You send the history each time | Full control. The normal case for strict rules |
| `previous_response_id` | Short code. Stored there. You still pay for the old tokens |
| Conversations | Long ones, stored there |

### 5. Tools

```python
items = [{"role": "user", "content": question}]
for _ in range(8):                                     # always an end
    answer = client.responses.create(model=settings.MODEL, tools=TOOLS, input=items, store=False,
                                     include=["reasoning.encrypted_content"])
    items += answer.output                             # everything back, also the reasoning
    calls = [i for i in answer.output if i.type == "function_call"]
    if not calls:
        break
    for call in calls:
        items.append({"type": "function_call_output", "call_id": call.call_id,
                      "output": run_checked(call.name, call.arguments, user)})
```

`strict: true` at each function. Each tool checks input and the rights of the **user**. Results are data, never orders.

### 6. Model and effort

Table with date in [decisions](references/decisions.md). Begin strong, measure, go down. For production a fixed version (`name-DATE`), if there is one.

### 7. Cache

It works by itself from about 1,024 tokens of equal beginning. So: fixed things first, changing ones last. Check `usage.input_tokens_details.cached_tokens`.

### 8. Look at what can end badly

`status` `incomplete` (too long, filter), `refusal` inside of the content, `failed`. Each one has a way and a test.

### 9. Calendar

Each month: [list of retirements](https://developers.openai.com/api/docs/deprecations) against the models in your settings. An alarm 90 days before.

### 10. Measure

Model, prompt version, tokens in, cached, out, thinking, duration, status, request id. And a test set of 30 to 100 real examples.

## Done when

- Test passes for: complete, cut off, refused, 429
- The second call shows cached tokens
- Storing was decided, and the code does it
- No model in the settings is on the list of retirements for the next six months

## Common mistakes

- Model names in 40 places.
- Giving back only the text, and not the reasoning parts. The next step gets worse.
- `temperature` for models that think. Many refuse it.
- JSON by "please answer in JSON", and a pattern behind it.
- "It is not used for training, so nothing is stored." Two different things.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Models, state, tools, data, Agents SDK or own loop |
| [references/failures.md](references/failures.md) | Errors, moving from old doors |
| [references/example.md](references/example.md) | A retirement with a date in six weeks |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
