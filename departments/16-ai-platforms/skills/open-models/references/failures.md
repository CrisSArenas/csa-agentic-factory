# Open model failures: sign, cause, proof, repair

## A. Strange or stupid answers

Check in this order. The first two are almost always it.

| Sign | Cause | Prove |
|---|---|---|
| Goes on writing, asks itself questions, never stops | Wrong or no template. Or a **base** model | Print the finished text that goes to the model. Compare with the model page |
| Marks such as `<|im_end|>` in the answer | Mark for stopping is missing | Settings, `generation_config.json` |
| Forgets the beginning, ignores the instruction at the top | Input was cut | Count tokens against the set length. Ollama: `num_ctx` |
| Repeats itself endlessly | Temperature 0 with a small model, or too strong compressing | Settings of the page. `Q5` or `Q8` instead of `Q3` |
| Good in English, bad in Spanish | Little training in it | Own test in this language |
| Invents facts | Small model, question about knowledge | Give it the text. Say: "If it is not in it, answer: not found" |
| Rubbish, `!!!!`, NaN | Form of numbers not fitting to the card, broken file | Checksum, other form (`bf16`) |
| Good yesterday, bad today | `latest` was loaded new | Fixed version |

## B. It does not load

- `unknown architecture`: the program is older than the model. Update.
- `401`, `gated`: terms must be accepted on the page, with a login. By a person.
- `out of memory`: `gpu-planning`.
- It wants `trust_remote_code`: read first. Often a newer version of the library knows the model without it.
- Half loaded: disk full, or connection lost. Checksum.

## C. JSON and tools

Small models forget brackets and invent fields. Force the form through the **server** (structured output, grammar), and not through the prompt. Then check the content by code. Tools: does the model know tools at all, and does the server use the right parser for it?

## D. Slow on the laptop

1. Is the card used? Ollama: `ollama ps` shows `100% GPU`, or a part on the processor.
2. Model is larger than the memory of the card: a smaller one is mostly better than a half-loaded large one.
3. Thinking is on: 800 invisible words for "yes".
4. Long input: counts anew each time.

## E. The license is discovered late

Signs: in production since March, and somebody reads the license in June. So the license is step 2. Now: list of places, talk with a lawyer, a second model with Apache or MIT that has passed the test already. That is why you test three to five.

## F. Somebody has published a "better" version

`name-uncensored-merged-v3-final`. Nobody knows what is in it. Tests of the filters are gone, license unclear, perhaps with a hidden behavior for a certain word. Not for work.

## G. Ranking and reality

The tasks of the ranking were in the training. The order is made by users who like long answers. It was measured with thinking and in 16 bit. In your language nobody has measured. Use rankings for choosing **whom** you test, and not for deciding.

## H. Cleaning up

Models lie in large folders (`~/.cache/huggingface`, `~/.ollama/models`): 20 to 200 GB each. List them, ask, then delete. And stop servers that you started: they hold the memory of the card, also when nobody asks.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
