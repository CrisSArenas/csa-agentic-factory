# Claude failures: sign, cause, proof, repair

## A. 400 after changing the model

| Field in the code | On the newest models | Instead |
|---|---|---|
| `thinking: {type: "enabled", budget_tokens: N}` | Refused | Leave it away, set `effort` |
| `thinking: {type: "disabled"}` | Refused on most | `effort: "low"` |
| `temperature`, `top_p`, `top_k` | Refused | Say it in the prompt |
| Last message is from the assistant (begun answer) | Refused | Structured output, or an instruction |
| `tool_choice` `any` or a name | Refused on most | `auto`, and say in the prompt when to use it. For JSON: structured output |
| ID with a date behind it, invented | 404 | Exact ID from the page of models |

Before changing: read the guide for moving to this model, and run your test set. Prompts for old models are often too strict for new ones. Shouting in capitals makes new ones too eager.

## B. The cache is always 0

`cache_read_input_tokens == 0` on the second call:

1. Something changes at the front: date, name, random number, order of the JSON keys, list of tools
2. Too short for this model
3. Other model, other effort, other tools than in the first call
4. More than 5 minutes later
5. Both started at the same moment: the first had not written it yet

Find it: store two complete requests, and compare them letter by letter. Or ask the API: `diagnostics`.

Something must change in the middle of a conversation? Add a message with the role `system` at the end (newer models), and do not touch the beginning.

## C. Cut off, or empty

- `stop_reason: "max_tokens"`: thinking counts too! 16,000 is a good start, more with streaming.
- Parsing dies: the JSON was cut off. First look at `stop_reason`, then read.
- `content` is empty after a tool result: a text was put beside the results. Only the results, then it goes on.

## D. 429, 529, 5xx

| Code | Means | Do |
|---|---|---|
| 429 | Your limit: requests, tokens in, tokens out by the minute | The SDK waits by itself (`retry-after`). Then: spread, cache (reading mostly does not count), batch, ask for more |
| 529 | Overloaded, for all | The same, with longer pauses. A second model as a reserve |
| 500, 504 | Their fault, or too long | Streaming. Repeat, at most two or three times |
| 413 | Too large | Files API, smaller pictures |
| 401, 403 | Key, workspace | Do not repeat |

Write down the `request-id`. Support asks for it.

## E. Tools

| Sign | Cause |
|---|---|
| `tool_use ids were found without tool_result` | A result is missing. Each call needs one, also a failed one: `is_error: true` with a helpful text |
| It no longer calls several at once | Results were sent in several messages. All belong into **one** |
| Wrong tool | Two have almost the same description. Say when **not** |
| Invents input | Field description, `enum`, `strict: true`. "If it is missing, ask" |
| Circle | An end after N rounds. And the error text tells it nothing new |
| Input is broken while streaming | Check against the schema before running |

## F. Refusal

HTTP 200 and `stop_reason: "refusal"`. Look at `stop_details` for the kind. Harmless content can be hit, mostly in medicine, security, chemistry. Ways: say more about the purpose, the built-in way to another model (`fallbacks`, beta), and an honest text for the user. Never a blank page.

## G. Slow

Time until the first word: long input without cache, high effort, large model. The newest models show no text while they think: a user sees nothing for a while. Show progress, or ask for the summary of the thinking. Then: shorter answers, smaller model, several calls at the same time.

## H. The answer got worse, and nobody changed anything

Somebody did. Prompt, data of the search, length of the history, an old ID that now leads to something else? That is why each call writes down the version of prompt and model.

## Checked

Checked on 2027-01-01: [errors](https://platform.claude.com/docs/en/api/errors), [limits](https://platform.claude.com/docs/en/api/rate-limits), [cache](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
