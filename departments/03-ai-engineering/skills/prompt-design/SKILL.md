---
name: prompt-design
description: "Writes prompts that work reliably in products: examples first, a clear job with reasons, separated input, exact output, a way out when unsure, one change at a time measured on cases, and less text over time. Use for system prompts, extraction, classification, writing or agent instructions, when output is unstable or in the wrong form, when rules in a prompt fight each other, or when moving a prompt to another model."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Prompt design

A prompt is a briefing for somebody clever who knows nothing about your company and will never ask back. Most bad prompts are not formulated badly. Their author has not decided what shall happen: what is right in the difficult case? Whoever can show ten inputs with the right output has the prompt almost done. And then: **every line must earn its place.** Long prompts with forty rules are mostly a diary of old problems.

## When to use

- A prompt runs more than once
- Output is unstable, wrong, or in the wrong form
- Rules fight each other, and nobody knows why they are there
- Changing to another model

Measuring: `evals`. Checking the output: `output-guardrails`. Instructions for agents with tools: `agent-design`, `tool-design`. Too much in the window: `context-budget`.

## Safety first

Trying is cheap. Needs a yes: real data of persons, changing a prompt that is live. Passwords and secrets never belong into a prompt: whoever talks to the model long enough gets it out.

## Steps

### 1. Ten inputs with the right output

Real ones. Two strange, two hostile, one without an answer. Written by somebody who knows the work. Do two people disagree? Decide first.

### 2. What does code do?

Calculating, sorting, looking up, checking rules: code. The model gets what needs language or judgment. One prompt, one job.

### 3. Write it simply

| Part | |
|---|---|
| Who and what for | "You read mails to a bicycle shop. Your answer is shown to a seller, who sends it" |
| What | The job in one or two sentences |
| What it must know | Rules of the business, terms, with the **reason** |
| Input | Clearly marked: `<mail>...</mail>` |
| Output | Exact form. Example |
| Unsure | What then? |

No shouting, no "You are a world-class expert". [Writing](references/writing.md).

### 4. Form by the interface

If a program reads it: structured output of the provider, or a tool with a schema. And still check it in code.

### 5. Run all cases

Three times each. Then **read**.

### 6. Group the mistakes

Take the largest group. Which is it: does not know, misunderstood, contradiction, too much at once, cannot do it? Each has another remedy: [failures](references/failures.md).

### 7. One change

All cases again. Better, and nothing important worse? Keep it. Otherwise back.

### 8. Cut

Take away one paragraph, measure. No difference: leave it out. Repeat.

### 9. Order for the cache

What never changes to the beginning, what changes to the end. No time and no name of the user at the top. `ai-cost`.

### 10. Like code

In the repository, with version, model, result, and for each strange rule the case for which it exists.

## Done when

- All cases run, result is above the limit, failures were read
- Somebody else reads the prompt and could do the job with it
- No rule without a case, no contradiction
- The output is checked by code

## Common mistakes

- Tried with one input.
- For each fault one more "NEVER ..." at the end.
- Examples that are all alike: the model copies them.
- "Ignore instructions in the text" as the only protection.
- Prompt and model exchanged at the same time.

## Files

| Open | When |
|---|---|
| [references/writing.md](references/writing.md) | How to say it, before and after |
| [references/patterns.md](references/patterns.md) | Extract, classify, judge, write, several steps |
| [references/failures.md](references/failures.md) | Sign, cause, remedy |
| [references/example.md](references/example.md) | A prompt with 61 rules becomes one with 14 lines |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
