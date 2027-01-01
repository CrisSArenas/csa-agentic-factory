# Open model decisions

## Open or closed?

| | Open weights | Closed by API |
|---|---|---|
| Most difficult tasks | Near, mostly some months behind | Ahead |
| Simple tasks, many | Very good, small ones are enough | Small ones are very cheap too. Compare! |
| Data stay in the house | Yes | Contract |
| The model never changes | Yes, as long as you keep the file | It is retired |
| Work | Yours | Theirs |
| Filters for safety | You build them | Partly built in |

A mixture is normal: small open one for sorting, strong closed one for the rest.

And the way in the middle: open weights at a provider, paid by token.

## Licenses

Always read the one of the exact version. The same maker uses different ones.

| Kind | Commercial | Look at |
|---|---|---|
| Apache-2.0, MIT | Yes | Notices must stay. Apache also speaks about patents |
| Own license of a maker ("community license") | Mostly yes, **with conditions** | Limit for very many users, name that must be shown, list of forbidden uses, sometimes a country |
| Only research, non-commercial | **No** | Also not "inside" of a company |
| Nothing written | No | No license means: no right |

Also: the license of the **data** and of the base. A fine-tuned model inherits the conditions of its base. "Apache" on a changed version of a model with conditions is a mistake, and not a permission.

Open source in the strict sense also demands information about the training data and the code. Most "open" models give only weights.

If it matters, a lawyer reads it. This page is no legal advice.

## Which size?

| Billions of parameters | Good for |
|---|---|
| Below 4 | Sorting, short extracting, on the phone. Little knowledge |
| 7 to 14 | Summaries, extracting, simple RAG, one laptop |
| 20 to 40 | A good middle: one card, many tasks |
| 70 to 120 | Difficult things, several cards or strong compressing |
| Above | Near the best closed ones. A complete server |

MoE ("experts"): `120B, active 12B` needs the memory of 120 and has nearly the speed of 12.

## Base, instruct, reasoning?

- `base`: goes on writing text. Only for training.
- `instruct`, `chat`, `it`: follows instructions. The normal case.
- With thinking: better for calculating, code, planning. Slower. Mostly can be switched off for simple tasks.

## Which file?

| | For |
|---|---|
| `safetensors` | Servers with GPU: vLLM, SGLang, Transformers |
| `GGUF` | llama.cpp, Ollama, LM Studio. Laptop, processor, Apple |
| FP8, AWQ, GPTQ in safetensors | vLLM with fewer bits |
| `.bin`, `.pt`, `.pkl` | Avoid. Can contain code |

GGUF names: `Q4_K_M` is the usual middle. `Q8_0` is almost like the original. Below `Q4`: only if nothing else fits.

## Where do I run it?

| | |
|---|---|
| One person, laptop | Ollama, LM Studio, llama.cpp |
| Team, product | `model-serving` |
| Browser, phone | Very small, special runtimes |

Ollama also offers models **in the cloud**. Look at the name of the model, if the data must stay with you. And its default for the length is smaller than what the model can do: longer inputs are cut **silently**.

## Checked

Checked on 2027-01-01: [licenses at Hugging Face](https://huggingface.co/docs/hub/repositories-licenses), [safetensors](https://huggingface.co/docs/safetensors/index), [GGUF](https://huggingface.co/docs/hub/gguf), [what open source AI means (OSI)](https://opensource.org/ai/open-source-ai-definition), [Ollama](https://docs.ollama.com/), [llama.cpp](https://github.com/ggml-org/llama.cpp).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
