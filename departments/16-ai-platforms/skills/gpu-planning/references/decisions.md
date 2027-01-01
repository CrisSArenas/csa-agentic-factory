# GPU decisions

## Is an own model worth it?

| Good reasons | Bad reasons |
|---|---|
| Data may not leave the house, really, in writing | "It is free" |
| Constant, large load, day and night | Some hundred calls a day |
| A small own model does one task better | "We want to be independent", without people for it |
| No internet at the place | The API has been down once |

Between both there is a third way: the same **open** model at a provider, paid by token. No card, no night duty, and you can move.

## When does it pay off?

```
Example. Card: 2.50 an hour. Measured: 2,500 tokens a second at full load

busy 100%:  2.50 / 9.0 million  = 0.28 for a million
busy  50%:                        0.56
busy  15%:                        1.85
busy   5%:                        5.56
```

(Made-up price.) Plus a second card as a reserve: double. Plus a person: a fifth of a salary at least.

## Which card?

Look first at **memory**, then at the speed of the memory, then at computing power.

| Class | Memory | For |
|---|---|---|
| Consumer and workstation | 16 to 48 GB | Trying out, small models, single users. Look at the license terms for data centers |
| Data center, middle | 24 to 48 GB | Small models in production |
| Data center, large (A100, H100, H200 and newer, AMD MI300 class) | 80 to 300 GB | Large models, many users |
| Apple and other machines with shared memory | 64 to 512 GB | Large models for **one** person, slowly |
| Own chips of the clouds (TPU, Trainium, Inferentia) | | Cheap in large number. Does your model and program run there? |

The newest card is often the cheapest **for a token**, and the most expensive by the hour. Calculate by token.

## Rent, reserve, buy?

| | |
|---|---|
| By the hour | Trials, peaks. Sometimes there are none |
| Spot | Training with saving in between, batch. Away within minutes |
| Serverless GPU | Uneven load. Loading a large model takes 30 seconds to minutes |
| Reserved for a year | Constant load, after three months of measuring |
| Buy | Above two to three years of constant use, and a room with power and cooling. A large server draws several kW |

## How many bits?

8 bit (FP8): mostly no difference that one can measure. 4 bit: small loss, for difficult tasks and long inputs more. Below 4: for trying out. **Test with your examples**, and not with a table from the internet. Memory for the conversation can be stored in 8 bit too.

## Fine-tuning

| Way | Memory, roughly | |
|---|---|---|
| QLoRA | Weights in 4 bit + 20 to 50% | 8 billion on one card with 24 GB |
| LoRA | Weights in 16 bit + 20 to 50% | 8 billion on 24 to 48 GB |
| Complete | 16 bit x 4 to 8 | 8 billion: 64 to 130 GB |

First ask if it is needed at all: `fine-tuning`.

Time: `examples x tokens x rounds / tokens a second when training`. 5,000 examples with 1,000 tokens, 3 rounds = 15 million tokens. At 3,000 a second: 83 minutes. So often it is **hours**, and not weeks.

## Training from zero

Almost never. The smallest useful ones cost millions. If somebody says it in a meeting, ask for the goal.

## Checked

Checked on 2027-01-01: [NVIDIA H100](https://www.nvidia.com/en-us/data-center/h100/), [NVIDIA H200](https://www.nvidia.com/en-us/data-center/h200/), [forms with fewer bits in vLLM](https://docs.vllm.ai/en/latest/features/quantization/index.html), [settings for memory in vLLM](https://docs.vllm.ai/en/latest/configuration/optimization.html).

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
