# Serving decisions

## Settings, in the order in which they help

| Setting | Effect | Price |
|---|---|---|
| Shorter `--max-model-len` | More users at the same time | Long ones are refused. Say it nicely |
| FP8 instead of 16 bit | Half the weights, quicker | Test the quality |
| Prefix cache (on by default) | First word much quicker with equal beginnings | None. But order the prompt for it |
| `--max-num-seqs` | More in total, slower for each | Find the middle |
| Long inputs in pieces (chunked prefill, mostly default) | Others are not stopped | A little slower for the long one |
| Speculative decoding | Quicker for **few** users | Memory. Little gain or loss at full load |
| Several cards for one model | Larger model | Needs quick connections between them |

Change one, measure, keep or go back.

`--gpu-memory-utilization`: with newer versions of vLLM on NVIDIA cards, the server measures by itself what it needs, and this no longer has to be tuned. With older ones it is 0.9 and a reason for dying. Look at the page of **your** version.

## One server for several models?

| | |
|---|---|
| Small changes of the same base (LoRA) | Yes: `--enable-lora`, one card, many variants |
| Two small models on one card | Possible, with fixed shares of the memory. They disturb each other |
| Seldom used large ones | By token at a provider, or "asleep" with waking in seconds to minutes |

## Several copies: who gets the next one?

Round robin is bad here: requests are very different in length, and equal beginnings should go to the same copy. Better: least waiting, plus "same conversation to the same copy". In Kubernetes, the Inference Extension of the Gateway API does this. Small: a fixed assignment by conversation in the gateway.

## Chat and batch on the same card?

Yes, if chat has priority (`--scheduling-policy priority`), and batch is stopped when somebody waits. Or by time: batch at night. That is the best way to fill an empty card.

## How do I get answers in a fixed form?

The server forces it: `response_format` with a schema. 100% valid JSON, with little loss of speed. But the content can still be wrong, and a very tight form makes some models worse. Let it think freely first, then fill in the form.

## Safety

- In front: login, TLS, limits, log. Behind: only the gateway may reach the server
- Each customer's conversation: the prefix cache is shared. Time differences can show that somebody else has sent the same text. For separate customers: `cache_salt`
- No tools inside of the model server. It only calculates
- Models and server versions fixed, from your own store. Holes in these servers are found often: updates each month
- Inputs and outputs in logs: only if needed, short, few readers

## When better not by yourself?

Below about 15% busy. No people for the night. A model that changes each month. Then: same model, paid by token, same API form. You lose nothing, because your program only knows one address and one name.

## Checked

Checked on 2027-01-01: [vLLM](https://docs.vllm.ai/en/latest/), [its settings](https://docs.vllm.ai/en/latest/configuration/optimization.html), [its metrics](https://docs.vllm.ai/en/latest/usage/metrics.html), [SGLang](https://docs.sglang.ai/), [state of TGI](https://huggingface.co/docs/text-generation-inference/index), [Inference Extension](https://gateway-api-inference-extension.sigs.k8s.io/).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
