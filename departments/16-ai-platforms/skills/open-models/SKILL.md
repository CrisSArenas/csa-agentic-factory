---
name: open-models
description: "Chooses and checks open-weight language models: license, size, languages, safety of the files, own comparison, chat templates, quantization and running on a laptop or server. Use for 'which open model', Llama, Qwen, Mistral, Gemma, DeepSeek or similar, GGUF or safetensors files, Ollama or llama.cpp, license questions, strange answers from a local model, or replacing a closed model."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Open models

"Open" mostly means: you may download the weights. It does not mean: you may do anything with it, or you know what it was trained with. So three checks come before the first question: may I, can I, and is this file really what it says? After that, your own 50 tasks decide, and not a ranking.

## When to use

- "Which open model for this?"
- Replacing a closed one, or a mixture of both
- License, origin, safety of files
- A local model gives strange answers
- For memory and price: `gpu-planning`. For running with many users: `model-serving`. For changing it: `fine-tuning`

## Safety first

| Free to do | Needs a yes |
|---|---|
| Reading model pages and licenses, comparing | **Downloading and starting** a model on the computer of the user. It takes many GB and the complete machine |
| | Running code that comes with a model (`trust_remote_code`) |

Ask before you start Ollama or any other server. At the end: unload the model, stop what you started.

## Steps

### 1. Write the task and the limits

What exactly, in which languages, how long inputs, which machine, how quick, which rules (commercial, country, customers' data). "A chatbot" is not a task.

### 2. May I?

Read the **license file** of exactly this model, and not a blog. Table in [decisions](references/decisions.md). Look at: commercial use, number of users, country, name that must be shown, may outputs train other models, duties for versions that you have changed.

### 3. Can I?

`gpu-planning`: weights plus conversation. Rule for a first filter: in 4 bit about 0.6 GB for a billion, in 8 bit 1 GB, plus room.

### 4. Three to five candidates

Different makers, two sizes. Newest versions change each month: look at the page of the maker, and at two independent comparisons. What counts for you: your **language**, tools, long inputs, form of the answer.

### 5. Is the file clean?

- From the account of the maker, or somebody known. Compare the name letter by letter
- `safetensors` or `GGUF`. **No** `.bin`, `.pt`, `.pkl` from strangers: they can run code when they are opened
- `trust_remote_code=False`. If it is needed: read the code, fix the version (`revision=` with a commit)
- Write down: name, commit, checksum, license, date
- Copy into your own store, so that it is still there tomorrow

### 6. Your 50 tasks

Real ones, with a good answer, without names of people. Same prompt, each one with **its own** template. Judged blind. Plus 10 mean ones: wrong question, orders inside of the text, something it cannot know. `evals`.

### 7. The right marks

Each model was trained with its own marks around questions and answers. Let the program do it (`apply_chat_template`, or the chat endpoint of the server). Written by hand, it is wrong, and the model gets stupid **without an error**.

### 8. Settings

Take temperature and the others from the model page (`generation_config.json`). For extracting: low. Maximum length, and marks for stopping.

### 9. Fewer bits: test again

The same 50 tasks with the version that will run. Not with the large one.

### 10. Write a card

Name, commit, license, tested for what, **not** for what, result, date, owner, when do we look again?

## Done when

- License read, and a person has said yes to it
- The result of your own 50 tasks, blind, with number and price
- File with checksum in your own store
- The card exists

## Common mistakes

- First in a ranking, and weak in German.
- "Open source", and the license forbids competition or large companies.
- A small model with the knowledge question "who is ...". Small ones invent more. Give them the text.
- Comparing A in 16 bit with B in 4 bit.
- Measuring with the questions of the maker.
- Changing the model each month, because a new one is out.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Licenses, sizes, open or closed, formats |
| [references/failures.md](references/failures.md) | Strange answers, loading, languages |
| [references/example.md](references/example.md) | Tickets in five languages, on one laptop |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
