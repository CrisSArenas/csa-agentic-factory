---
name: sandbox-setup
description: "Builds a closed place for agents and untrusted code: chooses the wall by the danger, mounts only the work, keeps secrets outside, closes the network with a short list, limits resources, proves the wall by trying to break out, and brings results back through review. Use for unattended or long agent runs, running generated or foreign code, testing unknown skills and packages, or when permission prompts are switched off."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Sandbox setup

Rules tell an agent what it shall not do. A wall takes care that it **cannot**. That is the difference that counts as soon as nobody watches, or foreign code runs. A good closed place is not only safer, but also more comfortable: inside, it may do much without asking, because there is nothing there that one could lose. Two things are forgotten most: the **network**, and the **way back**.

## When to use

- Agent works for hours, or alone
- Code that a model has written is run
- Foreign skill, package, repository shall be tried
- Somebody wants to switch off the questions

Which rights at all: `permission-audit`. Images in production: `container-images`. Analyzing real malware: not here, that belongs to specialists.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Building it with invented data | Real data inside, opening the network further |
| Trying to break out, with harmless files | New software on the computer (Docker, virtual machine) |

## Steps

### 1. What is the danger?

| | Wall at least |
|---|---|
| Mistakes of an agent that one watches | Sandbox of the program for commands |
| Agent alone, own code | Container |
| Code of strangers, of users | Container with own kernel (gVisor, Kata), micro machine, virtual machine |
| Many customers on one machine | Virtual machine each, or a provider who does only that |

Details and limits: [walls](references/walls.md).

### 2. What goes in?

Only the work, best as a **copy**. Never: home folder, keys, socket of Docker, settings of the agent for writing.

### 3. Secrets

Outside. If something is needed: short, for one thing, few rights. Better: a helper outside that adds the key to the request, so that inside there is none.

### 4. Network

Closed. Then a short list: package source, git server, model. Through a proxy that checks names. Not: whole large sites where anybody can upload.

### 5. Limits

Processor, memory, number of processes, disk, time.

### 6. Inside

Normal user, no additional rights, system read-only where possible. [Recipe](references/recipe.md).

### 7. Try to break out

Ten trials from the list. All must fail. **Without this it is a hope.**

### 8. Way back

Results come out as a difference, and are looked at before they go anywhere. Files from inside can contain something: hooks, settings of the editor, links.

### 9. Throw away

After each job everything new. Nothing remains that the next one could find.

### 10. Comfortable enough

Does the normal work run in it? Otherwise people go around it.

## Done when

- Ten breakouts tried, all failed, in the pipeline
- No secret can be found inside, searched for
- A normal job ends, result came out by review
- It is thrown away and built anew with one command

## Common mistakes

- "It runs in Docker", with the home folder and the socket inside.
- Files closed, network open: everything readable can leave.
- List of forbidden commands, and it is called a sandbox.
- Result copied back, and the hook in it runs outside.
- The same container for weeks.

## Files

| Open | When |
|---|---|
| [references/walls.md](references/walls.md) | Kinds of walls, what they hold |
| [references/recipe.md](references/recipe.md) | Container, network list, trials |
| [references/failures.md](references/failures.md) | Something does not run, or gets out |
| [references/example.md](references/example.md) | An agent for the night |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
