# OpenAI failures: sign, cause, proof, repair

## A. Errors after a model change

| Message | Cause | Repair |
|---|---|---|
| `Unsupported parameter: 'max_tokens'` | Older name | Chat: `max_completion_tokens`. Responses: `max_output_tokens` |
| `Unsupported value: 'temperature'` | Models that think | Leave it away. Say it in the instructions |
| `model_not_found` | Retired, typing error, or your project has no right | List of models for **this** key |
| `reasoning.effort` has an unknown value | Not each model has each step | Page of the model |
| Answers are shorter, or longer | Each generation is different | `text.verbosity`, and say the wanted length |

## B. Structured answer

- `output_parsed` is `None`: the model has **refused**, or it was cut off. Look at `status` and at `refusal` in the content.
- `Invalid schema`: with `strict`, each field is required, and `additionalProperties: false`. Optional: `null` as a second type.
- The form is right and the content is wrong. The schema cannot prevent that. Check numbers, dates and ids by code.
- Very large schemas: the first call is slow, because it is prepared.

## C. Tools

| Sign | Cause |
|---|---|
| `No tool output found for function call` | An output is missing, or the `call_id` is wrong |
| `reasoning item ... without its required following item` | The history was cut in the middle. Keep parts that belong together |
| It asks the same again and again | The result says "error", and not why. An end after N rounds |
| `arguments` cannot be read | It is a **text** with JSON. Parse it, and check it |
| It calls something that it should not | `allowed_tools`, rights in the tool, approval |

## D. 429

Two different things with the same number:

- `rate_limit_exceeded`: too quick. Wait, with growing pauses and chance. The headers `x-ratelimit-*` show what is left.
- `insufficient_quota`: **money or limit of the project is used up.** Repeating never helps. Alarm.

## E. Bill

1. By project and key: who?
2. Thinking: `output_tokens_details.reasoning_tokens`. Mostly the largest part. Effort down
3. Cached share near 0: something changes at the front
4. The history grows with each step: 30 steps x 40,000 tokens. Shorten old tool results
5. Built-in tools have their own price for each call

## F. Moving to Responses

| Chat Completions | Responses |
|---|---|
| `messages` | `input` (also a simple text) and `instructions` |
| `choices[0].message.content` | `output_text`, or go through `output` |
| `response_format` | `text.format` |
| `tools: [{type, function: {...}}]` | `tools: [{type, name, parameters, strict}]`, flat |
| `tool` message | `function_call_output` with `call_id` |
| `reasoning_effort` | `reasoning: {effort}` |

`instructions` are **not** taken over with `previous_response_id`. Send them each time.

One path after the other: same test set, old and new beside each other. Compare quality, price, time.

## G. From the Assistants API

It no longer exists. Assistant -> your own settings in code. Thread -> Conversation, or your own table. Run -> one Response, and your loop. Old threads cannot be moved by a button: if they are needed, they must come from your own copy.

## H. Cut off and slow

`incomplete_details.reason`: `max_output_tokens` (thinking counts too) or `content_filter`. Long work: `background=True`, and ask for the state. It is stored for that. Streaming for everything at which people wait.

## Checked

Checked on 2027-01-01: [moving to Responses](https://developers.openai.com/api/docs/guides/migrate-to-responses), [structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs), [retirements](https://developers.openai.com/api/docs/deprecations).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
