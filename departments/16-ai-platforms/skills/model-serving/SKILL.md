---
name: model-serving
description: "Runs language models for many users with vLLM, SGLang, llama.cpp or a managed service: server settings, batching, prefix cache, limits, scaling, safety, health and measuring. Use for slow or unstable self-hosted models, time to first token, tokens per second, requests waiting, preemption, autoscaling GPUs, putting an open model into production, or an OpenAI-compatible endpoint of your own."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Model serving

A server for models is a kitchen with one stove. All dishes share it, and a long one holds up the short ones. Good servers cook many at the same time. Your work is to decide how many, how long they may be, and what happens when guest 51 comes in.

## When to use

- An open or own model for a team or product
- Slow, unstable, waiting, dying
- Scaling, two models on one card, updates without a pause
- For memory and number of cards: `gpu-planning`. For choosing a model: `open-models`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Writing settings, reading metrics | Starting a model server on the computer of the user |
| Calculating | Renting cards, changes in production, load tests |

The servers have **no** real protection of their own. Never directly on the internet, not even "for a moment". `--api-key` protects only a part of the addresses.

## Steps

### 1. Write the goal

Users at the same time, usual and longest input, length of the answer, time until the first word (p95), words each second. Is somebody waiting, or is it batch?

### 2. Which server?

| | For |
|---|---|
| **vLLM** | The normal case: many models, many users |
| SGLang | The same league. Strong with equal beginnings and structured answers |
| llama.cpp, Ollama | One to a few people, processor, Apple |
| Service of a cloud, or open model by token | You don't want to care for servers |

Hugging Face TGI is only maintained with small repairs now. Don't begin with it.

### 3. Start with few settings

```
vllm serve MAKER/MODEL \
  --revision COMMIT --served-model-name contracts-v3 \
  --max-model-len 16384 --max-num-seqs 64 \
  --host 127.0.0.1 --port 8000
```

- `--max-model-len`: what you **need**, and not what the model can do
- `--max-num-seqs`: at most at the same time. The rest waits
- Own name, so that the model behind can change
- Equal beginnings are remembered by default (prefix cache). So: fixed text first

### 4. Try it alone

One question, with the right template through `/v1/chat/completions`. Compare with the answers from your test (`open-models`). Only then speed.

### 5. Measure the curve

With **your** lengths: 1, 2, 4, 8 ... users. For each step: first word p95, tokens a second for one, total, waiting. Look for the bend. `vllm bench serve` does it. Work at 70% of the bend.

### 6. Limits before the server

A gateway in front: login, limits for each user, longest input, patience, number of waiting ones. At the top: refuse quickly with 429, instead of letting 400 wait for two minutes.

### 7. Watch four numbers

| | vLLM | Alarm |
|---|---|---|
| Waiting | `vllm:num_requests_waiting` | Above 0 for some minutes |
| How full is the memory for conversations | `vllm:kv_cache_usage_perc` | Above 90% |
| First word, p95 | `vllm:time_to_first_token_seconds` | Above the goal |
| Thrown out and begun again | `vllm:num_preemptions_total` | Rising |

Use of the card in percent says almost nothing.

### 8. Healthy means: it answers

Starting needs minutes: loading, warming up. So a startup check with patience, and a readiness check that **really asks a small question**. The address `/health` is green when the process lives.

### 9. Updates

New one beside the old, warm it up, your test set against it, 10% of the traffic, compare, then all. The old one stays for a day. Two cards are needed for that for an hour: plan them.

### 10. Scaling

Signal: waiting requests, and not processor. New copies need 2 to 10 minutes: model on a quick local disk, image without the model. Smallest number that survives the loss of one.

### 11. Prove it

Curve, one server killed under load, a very long input, 200 at once. What do users see?

## Done when

- The curve exists with your lengths, and the limits follow from it
- The loss of one server was tried
- Quality of the running version was tested, and not of another one
- No address can be reached without login

## Common mistakes

- Benchmark with 128 tokens in, 128 out. Real: 6,000 in.
- All settings from a blog, at once.
- Queue without an end.
- One long input of 100,000 tokens stops all others.
- Model loaded from the internet at each start.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Settings, several models, scaling, routing, safety |
| [references/failures.md](references/failures.md) | Slow, dies, wrong answers |
| [references/example.md](references/example.md) | 50 users, one card, 19 seconds |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
