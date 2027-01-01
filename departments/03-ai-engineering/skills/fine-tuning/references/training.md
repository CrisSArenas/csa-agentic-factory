# Training

Checked on 2027-01-01: [Transformers](https://huggingface.co/docs/transformers/training), [PEFT with LoRA](https://huggingface.co/docs/peft/index), [TRL](https://huggingface.co/docs/trl/index). Names of settings change: look them up for your version.

## LoRA

Instead of changing all weights, one trains small additions beside them. Result: a file of some 10 to 100 MB. One card is often enough, and several such files can share a base model. QLoRA: base model loaded in 4 bits, needs still less memory.

Full training: seldom needed, more memory, forgets more.

## Settings that matter

| | Begin | If |
|---|---|---|
| Learning rate | LoRA 1e-4 to 2e-4, full 1e-5 to 2e-5 | Jumps: lower. Does not move: higher |
| Passes over the data | 1 to 3 | Checking gets worse: stop earlier |
| Rank `r` | 8 to 16 | Difficult task, much data: 32 to 64 |
| Size of a step (batch, collected) | 8 to 32 | Memory: small ones, collected |
| Length | Covers 95% of the examples | Cut off ones: throw away or shorten cleanly |
| Loss only on the **answer** | Yes | Otherwise it learns to write questions |

Everything else: as given. Save each so and so many steps.

## Memory, rough

Base model: number of parameters x bytes. 8 billion in 16 bits = 16 GB, in 4 bits about 5 GB. Plus additions, intermediate values by length and batch. 8 billion with QLoRA and 2,000 tokens goes onto 16 to 24 GB. Try with the **longest** example first, and not with the first one. `gpu-planning`.

## Before the long run

1. 20 examples, 50 passes: can it say them by heart? No: form, template or loss wrong
2. Print one example as the model **really** gets it, with all special signs. Is the end sign in there? Otherwise it will never stop
3. Store, load, ask: same answer as before storing?

## Curves

| Training | Checking | Means |
|---|---|---|
| Falls | Falls | Go on |
| Falls | Rises | Learns by heart. Take the saved one before |
| Flat | Flat | Rate too small, form wrong |
| Jumps | | Rate too large, broken examples |
| Falls to 0 at once | | Data too easy, answer stands in the question |

The loss is no quality. At each saved state let 30 cases run, and read five.

## Preference

First with examples, then by preference. Pairs: both plausible, **one** difference. Is the better one always longer? Then it learns "longer". Look at lengths.

## Reward by a checker

It will find each hole in the checker. Tests that one can delete, a format that always gives points. Read outputs with the **highest** reward. Strange? Close the hole, begin anew.

## Afterwards

Merge, or load the addition beside it? Quantize: measure **after** it again. Card: base model with version, data, settings, seed, results by group, for what it is **not**.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
