---
name: rag
description: "Builds answers from your own documents, with sources, and measures each part. Use when a model must answer from files, tickets, wikis or databases it was not trained on."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# RAG

RAG means: find the right text first, then let the model answer from it.

## When to use

- The knowledge is private, changes often, or needs a source.
- If all the text fits easily in one prompt, just put it there.

## Steps

1. Write 30 real questions with the place of each answer. Add 5 that have no answer.
2. Clean the text and remove old copies.
3. Split it where the meaning changes. Keep title, source, date and access rights.
4. Start with keyword search and write down how often the right piece is in the first 5.
5. Add meaning-based search, then a second sorting step. Keep only what raises the number.
6. Write the answer prompt: use only these pieces, name the source, say when it is not there.
7. Measure the answers: correct, supported by the source, and honest when there is none.
8. Set up updates and deletions, and watch the questions without answers.

## Where is the problem?

| You see | Look at |
|---|---|
| The right piece was not found | Cleaning, splitting, search |
| It was found, but the answer is wrong | Prompt, model, too many pieces |
| The answer is right, but old | Updates |
| The user sees something private | Access rights in the search. Stop and fix it now |

## Done when

- Search and answers each have their own score.
- Questions without an answer get "I don't know".
- Access rights were tested with two different users.

## Common mistakes

- Choosing a vector database on day one.
- Improving the prompt when the search is the problem.
- Trusting text in documents. It can contain instructions for your model.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
