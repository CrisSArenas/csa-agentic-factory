---
name: fine-tuning
description: "Decides whether training a model is worth it and does it properly: a prompt baseline to beat, clean examples with rights, separate test data, small first run, reading real outputs, checks for forgotten abilities, full cost and a plan for the next model. Use for a fixed style or format, high volume with a small model, distillation, LoRA or hosted fine-tuning, preference training, or when a trained model got worse."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Fine tuning

Training changes **how** a model answers, and hardly what it knows. It is good for form, style, narrow tasks with many examples, and for making a small one do the work of a large one. It is bad for facts that change. And it is no single step: with each new base model, each new rule, one does it again. So first the question: has a good prompt with good examples really been tried? In most cases the project ends there, happily.

## When to use

- The best prompt does not reach the limit, and the mistakes are of **form or judgment**
- Very much volume, and a small model shall take over from the large one
- Fixed style, own categories, own short language
- A trained model has become worse, or forgets

Knowledge that changes: `rag`. Which base model: `open-models`, `model-choice`. Running it: `model-serving`. Classic tables with numbers: a tree method, and no language model.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Building examples, small trial | Data of persons or customers in training: cannot be taken out again |
| | Long or expensive runs, new contract |

Outputs of another model as examples: may you? Read the terms of the provider. License of the base model too.

## Steps

### 1. What is there to beat?

Best prompt, with examples, measured on cases. That is the number. And a strong model with the same prompt: this is mostly the upper limit.

### 2. Is it worth it?

Calculate: saving for each call x calls - data, training, running, repeating twice a year. [Worth it?](references/worth.md)

### 3. Examples

200 to 1,000 good ones to begin. Exactly in the form of later use. Two people agree on the right output. Difficult cases, "I do not know" and refusals included. [Data](references/data.md).

### 4. Split

Training, checking, test. By customer, document, time, and **not** by chance, so that nothing nearly equal is on both sides. Test pile locked away.

### 5. Look at the data

Read 100. By hand. Each mistake in there will be learned faithfully.

### 6. Small run

100 examples, smallest setting. Does everything work, from file to answer? Can it learn 20 examples by heart? If not: fault in the form.

### 7. The real run

LoRA or the service of a provider. Few settings. Watch the curve for checking: does it rise again, stop. [Training](references/training.md).

### 8. Read and compare

Against the prompt, case by case. Three repeats. By group.

### 9. What has it forgotten?

Other tasks, other languages, safety, "I do not know". 50 cases that have nothing to do with it.

### 10. Live, with a way back

A small share first. Card of the model: data, settings, result, limits. Date for the next look.

## Done when

- Clearly better than the best prompt, on the locked pile, or equal at a much lower price
- General abilities and safety were checked
- It can be repeated from data version, settings, seed
- Costs for a year, including repeating, are written down

## Common mistakes

- Training to repair a bad prompt.
- 20,000 generated examples that nobody has read.
- Facts trained in. They are wrong in March.
- Only looked at the loss.
- Nobody knows who does it again in six months.

## Files

| Open | When |
|---|---|
| [references/worth.md](references/worth.md) | Yes or no, and which kind |
| [references/data.md](references/data.md) | Examples: form, number, cleaning, splitting |
| [references/training.md](references/training.md) | Settings, curves, sizes |
| [references/failures.md](references/failures.md) | Worse, forgets, learned by heart |
| [references/example.md](references/example.md) | 1.2 million short texts a month |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
