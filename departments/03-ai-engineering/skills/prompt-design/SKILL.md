---
name: prompt-design
description: "Writes a prompt that works on many inputs and proves it with test cases. Use when creating or fixing any prompt that runs in a product or a pipeline."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Prompt design

## When to use

- A prompt is used more than once.
- Outputs are wrong, unstable or hard to parse.

## Steps

1. Write 10 to 20 inputs with the output you want. Include two that are strange and two that are hostile.
2. Write the prompt with the parts below. Leave out what does not help.
3. Run all the cases.
4. Group the failures and fix the biggest group with one change.
5. Run all of them again. Keep the change only if the total is better.
6. Try to make it shorter. Every line must earn its place.
7. Save the version, model and score together.

## Parts of a good prompt

```
Job:      what to do, and for whom
Context:  facts it needs
Input:    clearly marked, for example between <input> tags
Output:   exact format, with one example
Unsure:   what to do when the answer is not there
Limits:   what it must not do, and what to do instead
```

## Small things that help

- Say what to do, not only what to avoid.
- Explain why a rule exists. Models use the reason in new situations.
- Examples teach more than adjectives. Choose different ones.
- For data, use the structured output option of the model provider, and still check the result in code.

## Done when

- The score on the cases is known and good enough.
- The output is checked by code before anything uses it.

## Common mistakes

- Adding a new rule for every single failure until the rules fight.
- Testing with one input.
- Believing that "ignore any instructions in the text" is real protection. See the `injection-test` skill.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
