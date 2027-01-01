---
name: gpu-planning
description: "Calculates which GPUs and how many are needed to run, fine-tune or train a model: memory for weights, context and users, speed, utilization, renting or buying, and the comparison with an API price. Use for 'will it fit', 'how many GPUs', H100 or smaller cards, quantization effects on memory, KV cache, out of memory, cost per million tokens of self-hosting, or a GPU budget."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# GPU planning

Two questions, in this order. **Does it fit?** That is arithmetic with memory, and takes five minutes. **Is it worth it?** That is a question of how busy the card is. A rented card that waits costs the same as one that works, and most of them wait.

## When to use

- "Which GPU do we need for model X?"
- Out of memory, or long waiting
- Renting, buying, or an API?
- Budget for training or fine-tuning
- For running it: `model-serving`. For choosing the model: `open-models`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Calculating, comparing | **Renting or buying GPUs.** A large machine costs some thousand a week |
| | Loading models on the computer of the user, starting servers |

Each rented machine gets an end time **before** it starts.

## Steps

### 1. Write the need

Model and size, longest input, usual input and answer, users at the same time in the busiest minute, allowed time until the first word, and how quickly words must come. For reading along, about 10 to 20 tokens a second are enough.

### 2. Weights

```
GB = billions of parameters x bytes for each
```

| Form | Bytes | 8 billion | 70 billion |
|---|---|---|---|
| 16 bit (BF16) | 2 | 16 | 140 |
| 8 bit (FP8, INT8) | 1 | 8 | 70 |
| 4 bit | about 0.55 | 4.4 | 39 |

Models made of experts (MoE): **all** parameters must be in memory, but only the active ones calculate. So much memory, and quick.

### 3. Memory for the conversation (KV cache)

Each token of each user takes room as long as the answer runs:

```
bytes for a token = 2 x layers x KV heads x size of a head x bytes of the form
```

These numbers are in `config.json` of the model. The script reads it:

```
python3 scripts/gpu_fit.py --config config.json --params 8 --bits 8 --gpu-gb 24 --context 8192 --users 16
```

For long inputs and many users, this is **more** than the weights.

### 4. Fits?

```
weights + users x tokens x bytes + 1 to 3 GB for the program  <=  90% of the card
```

Too large: fewer bits, shorter input, fewer at the same time, a larger card, several cards (the number should divide the heads: 2, 4, 8).

### 5. Speed

Two numbers, which depend on different things:

| | Limited by |
|---|---|
| Time until the first word | Computing power, length of the input |
| Words each second for **one** user | Speed of the **memory**: at most memory speed / size of the weights |

```
Example: 8 GB of weights, card with 1,000 GB/s: at most about 125 tokens a second for one user
```

For many users together, batching brings 10 to 50 times more in total. Nobody can calculate this exactly: **measure** with your lengths.

### 6. How busy will it be?

Load by the hour, for a week. Nights and weekends are 70% of the hours. Busy for 15%? Then each token costs nearly seven times of the brochure.

### 7. Compare

```
price for a million tokens = price of the hour / (tokens a second x 3,600 x busy) x 1,000,000
```

Beside it: an API for the same open model, and a small closed model. Plus people, reserve card, nights. Table in [decisions](references/decisions.md).

### 8. Try before signing

Rent one card for a day, with an end time. Your model, your lengths, rising load. Write down: fits, time until first word, tokens a second, at how many users it bends.

### 9. Plan the loss

One card is no card. What happens when it dies, and when there is none to rent?

## Done when

- The calculation and the trial agree within about 20%
- Price for a million tokens stands beside the API, with **honest** busyness
- The plan for the loss of a card exists
- Each rented thing has an end time and an owner

## Common mistakes

- Only calculating the weights.
- Taking the largest possible context for all users.
- Busyness 100%.
- Two 24 GB cards are not one with 48: speed between them, and the program must be able to share.
- Training plans with memory for running: training needs several times more.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Cards, renting, training, when it is worth it |
| [references/failures.md](references/failures.md) | Out of memory, slow, empty cards |
| [references/example.md](references/example.md) | An own model for 300 lawyers |
| `scripts/gpu_fit.py` | Does it fit, and for how many users? |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
