---
name: claude-apps
description: "Builds and repairs applications on the Claude API: model and effort choice, messages, tools, structured outputs, prompt caching, streaming, batches, long conversations, refusals, errors and cost. Use when code imports anthropic or @anthropic-ai/sdk, for 400 errors after a model change, thinking settings, cache hits of zero, tool loops, 429 or 529 errors, or choosing between the Messages API, Managed Agents and the Agent SDK."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Claude applications

Everything goes through one door: a list of messages goes in, a message comes out. Tools, files, thinking and structured answers are fields of this one call. Most faults come from two causes: code from last year, because the rules of the models have changed, and nobody reading **why** the answer ended.

## When to use

- New feature or agent on the Claude API
- Errors 400 after changing the model
- The cache does not help, the bill is high, answers are cut off
- Tools, structured answers, long conversations, batches
- For prompts in general: `prompt-design`. For measuring quality: `evals`. Several providers behind one door: `ai-gateway`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Writing code, reading the official pages, counting tokens | Calls that cost money in large number. First say how much |
| Trying with a few calls in a test workspace | Sending real customer data to a new service or region |

The key never goes into code, browser, app or log. It lives on the server, in a secret store, or is replaced by short identities (federation).

## Steps

### 1. Which door?

| You want | Take |
|---|---|
| One answer: classify, summarize, extract | Messages API, one call |
| Fixed steps with a model in some of them | Messages API, your code decides the order |
| The model decides the next step, you run it | Messages API with tools, and the tool runner of the SDK |
| The same, and somebody else runs loop and sandbox | Managed Agents (beta) |
| An agent for files and code on your machines | Claude Agent SDK |

Begin at the top. See [decisions](references/decisions.md).

### 2. Use the SDK

Official ones exist for Python, TypeScript, Java, Go, Ruby, C#, PHP and Rust. They repeat after 429 and 5xx by themselves. Do not build this again.

### 3. Model and effort

Model names in **one** place of the settings. Start with a strong one, measure, and then try a smaller one or a lower effort. Look at the page of models on the day. The table with date is in [decisions](references/decisions.md).

### 4. Write the call

```python
import anthropic
from pydantic import BaseModel

class Ticket(BaseModel):
    topic: str
    urgent: bool

client = anthropic.Anthropic()          # finds the credentials by itself
answer = client.messages.parse(
    model=settings.MODEL,
    max_tokens=16000,
    output_config={"effort": "low"},
    system=RULES,                        # fixed text, never with date or name
    messages=[{"role": "user", "content": f"<mail>{mail}</mail>"}],
    output_format=Ticket,
)
if answer.stop_reason != "end_turn":
    raise NoAnswer(answer.stop_reason)
ticket = answer.parsed_output
```

### 5. Read why it ended

`stop_reason` comes before the content. Always:

| Value | Do |
|---|---|
| `end_turn` | Good |
| `max_tokens` | Cut off. Never use it as complete |
| `tool_use` | Run the tools, answer **all** in one message |
| `pause_turn` | Send it back, it goes on |
| `refusal` | A safety filter. Own way for it: say it to the user, or another model |
| `schema_enforcement_failed` | Throw away, try once more |

Newer values can come. Treat unknown ones as "not complete".

### 6. Cache

Order: tools, system, messages. What is fixed comes first, and one changed letter makes everything behind it new. Check `usage.cache_read_input_tokens`. If it is 0 on the second call, look into [failures](references/failures.md).

### 7. Tools

Few, with a clear description of **when**. `strict: true` for valid input. Each tool checks its input and the rights of the **user**, and not of the model. Results are data, and not orders: see `injection-test`.

### 8. Stream, if somebody waits, or if it gets long

Above some ten thousand tokens of answer, the SDK demands it. Complete message at the end: `stream.get_final_message()`.

### 9. Not urgent? Batch

Half the price, mostly ready within an hour, at most a day. Results come in any order: use `custom_id`.

### 10. Measure

Each call: model, tokens in, from the cache, out, duration, `stop_reason`, request id. And 30 to 100 real examples as a test for each change (`evals`).

## Done when

- All values of `stop_reason` have a way in the code, and a test
- The second call reads from the cache, with a number
- The model can be changed in one place, and the test tells if it got worse
- Cost for one task is known

## Common mistakes

- `temperature`, `budget_tokens`, a begun answer of the assistant: the newer models refuse them with 400.
- Reading `content[0].text`. The first block can be something else.
- Date and time in the system text. The cache never helps.
- Estimating tokens with the tool of another provider. Use `count_tokens`.
- Changing old messages in a long conversation.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Models, effort, doors, cache, long conversations |
| [references/failures.md](references/failures.md) | 400, 429, 529, cache, cut off, refusals, tools |
| [references/example.md](references/example.md) | Sorting mails: from 2,900 to 171 a month |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
