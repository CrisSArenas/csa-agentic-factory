# Cloud AI failures: sign, cause, proof, repair

## A. Too many requests

Signs: `ThrottlingException` (Bedrock), 429 (Foundry, Google Cloud).

| Question | If yes |
|---|---|
| Is `max_tokens` far above the real answers? | Lower it. Often the complete solution |
| Several programs with the same limit? | Separate accounts, deployments, or a gateway with shares |
| All at the full minute? | Spread. A few tenths of a second of chance |
| Does each layer repeat? | Repeat in one place only |
| Only in the afternoon? | Shared capacity. Other region, global, reserved |
| A new account? | Small limits at the beginning. Ask for more, with numbers, weeks before |

The limit counts for a minute, but is watched in shorter pieces. 60 calls each minute at once in the first second is not the same as one each second.

`ServiceUnavailable`, 503: their side. Pause, second region, second model.

## B. Refused

| Message | Cause |
|---|---|
| `AccessDeniedException: ... not authorized to perform: bedrock:InvokeModel` | Role. For profiles: also the models in the other regions |
| `... with an explicit deny in a service control policy` | The rule for regions. The profile sends to a region that is forbidden. Use a profile that fits |
| Model "is not available" or terms not accepted | Somebody with rights must accept the terms once |
| `on-demand throughput isn't supported` | Use the inference profile instead of the model |
| Foundry 401 | Keys are off, or wrong scope of the token |
| Foundry `DeploymentNotFound` | Name of the **deployment**, and not of the model. New ones need some minutes |
| Google `PERMISSION_DENIED` | API off, role `aiplatform.user` is missing, model not switched on |
| `model not found` in this place | It does not exist in this region |

## C. Answer stops or is empty

- Foundry: `finish_reason: content_filter`, or 400 before. Which category, which level? Medicine, law and security hit it often. Own filter with other levels, decided in writing.
- Bedrock: `guardrail_intervened`. Trace shows which rule.
- Google: `finishReason: SAFETY`, `RECITATION`.
- The program shows nothing. It should say: "I cannot answer this here", with a way to a person.

## D. Another answer than directly at the maker

Same name, and: other version, a filter between, other default for effort or length, older API version without this function. Compare **request and answer** side by side with the same text.

## E. Slow

Region on the other side of the world. Global endpoint, this time far away. Cache does not exist here, or must be switched on in another way. New connection for each call. Then `p95` by region, for a day.

## F. The bill

| Cause | |
|---|---|
| Reserved capacity of a trial still runs | By the hour. First look there |
| A store for vectors for a knowledge base, also when nobody asks | Smallest size has a fixed price |
| Logs of all prompts | By GB |
| A loop of an agent | Limit for each run, and for each project |
| The bill shows only "Bedrock" | Profiles or projects for each team, with labels |

## G. Retirement overlooked

The model answers with an error, on a day that was in a mail to somebody who left. So: address of a group, list of models with dates each Monday, and never the last possible day.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
