---
name: ai-threat-model
description: "Maps how an AI app or agent could be misused and decides what to protect first. Use when designing or changing anything that uses a model, tools or outside text."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# AI threat model

## When to use

- A new AI feature or agent, a new tool, a new data source.

## Steps

1. Draw five boxes: **who talks** to it, **what it reads**, **what it knows**, **what it can do**, **where output goes**.
2. Mark every arrow that carries text from someone you do not control.
3. Ask the questions below for each arrow.
4. Write each risk as a sentence: "Someone who can ... could make it ..., so that ...".
5. Rate the harm and how easy it is.
6. Choose the protection. Prefer removing access, then limits in code, then a person's approval, then detection.
7. Give each of the top risks an owner and a test.

## Questions

- Can outside text change what it does?
- Can it see secrets or data of another user?
- Can it send data out: a link, an image address, an email, a tool?
- Can it do something that cannot be undone?
- Can someone make it run forever or cost a fortune?
- Can a wrong memory or document stay and mislead it later?
- Who finds out if it goes wrong, and how is it stopped?

## The dangerous mix

Private data + outside text + a way to send data out. With all three, assume that data can be stolen. Take one away.

## Done when

- The picture exists and the owner agrees with it.
- Each top risk has a protection outside the prompt.

## Common mistakes

- Listing fifty risks and fixing none.
- Thinking only about the chat window, and not about files, pages and tool results.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
