---
name: secret-sweep
description: "Finds keys, passwords and tokens that lie where they should not, and handles each in the right order: replace first, look for misuse, then remove, then prevent. Covers code, history, logs, images, notebooks, chats and prompts, without ever printing a value. Use before publishing a repository, after a key was committed or pasted, for a leaked-secret alert, or to move secrets out of files for good."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Secret sweep

A key that was visible once is known. Whoever deletes it from the code and thinks that it is fine has tidied up the scene, and the lock is still open. Public repositories are searched by machines within minutes. So the order is always: **exchange, look, clean up, prevent.** And the sweep itself must not become a leak: values never appear in a report, a ticket, a chat, or a prompt.

## When to use

- A repository becomes public
- Somebody has committed a key, or put it in a chat
- Notice of a provider: "Your key was found"
- Keys lie in files, and that shall end

Keys of agents and pipelines: `permission-audit`, `pipeline-audit`. Running misuse: `security-incident`. Personal data: `data-privacy`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Searching, with hidden values | Exchanging: something could stand still |
| | Rewriting history: changes everybody's copy |

Trying whether a key works is a **use**: only own ones, only a harmless question ("who am I?"), only after a yes.

**Name, kind, place, last four signs.** Nothing more. Output of tools with values hidden (`--redact`).

## Steps

### 1. Where?

Code, **whole history**, branches, tags, tickets, wiki, logs of the pipeline, images, packages already published, notebooks, backups, chats, prompts and traces. [Searching](references/search.md).

### 2. Real or not?

Example, placeholder, public key, expired? Or valid? In doubt: real.

### 3. Exchange

For each real one: new one, put it where it is needed, check that everything runs, **make the old one invalid**. Order if nothing may stand still: [exchange](references/rotate.md).

### 4. Was it used?

Log of the service since the day on which it became visible: unknown addresses, times, calls. What could it do? Count that as possible.

### 5. Used by strangers?

Then it is an incident. `security-incident`.

### 6. Clean up

Out of the present code. History only if the owner wants it: [history](references/rotate.md). It helps against looking, and not against what was copied.

### 7. Where do they belong?

Secret store of the cloud, of the pipeline, a manager. Program gets it when starting. Best: no stored key at all, but an identity with short-lived rights.

### 8. Prevent

Check before the commit, at the push (blocking by the provider), in the pipeline. In the log: filter by allowed fields.

### 9. Register

Which secrets exist, for what, owner, where stored, when exchanged, how. And a yearly practice: one exchange, with a clock.

## Done when

- Each find has a decision. Each real one is **invalid**, and that was tried
- Logs since becoming visible were looked at, for how long is written down
- New ones are stopped automatically, tried with an invented one
- The report contains no value

## Common mistakes

- Commit "remove key", and the key still works.
- History rewritten first, exchanged three days later.
- "The repository is private."
- Exchanged, and the old one left active "for the transition". For two years.
- Key pasted into an AI chat, to ask whether it is a key.

## Files

| Open | When |
|---|---|
| [references/search.md](references/search.md) | Places, tools, false hits |
| [references/rotate.md](references/rotate.md) | Exchange without standstill, history |
| [references/failures.md](references/failures.md) | Cannot be exchanged, is found again and again |
| [references/example.md](references/example.md) | A repository before being opened |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
