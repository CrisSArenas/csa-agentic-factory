---
name: ai-gateway
description: "Puts one controlled door in front of all AI models of a company: keys, limits, budgets, routing, fallback, caching, logs, data rules and cost for each team, with LiteLLM, Cloudflare, Kong, Portkey, a cloud gateway or a small own service. Use when teams use many AI keys, for surprise bills, provider outages, switching models, blocking personal data, usage reports, or choosing between a gateway and direct calls."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# AI gateway

When the third team uses AI, nobody knows anymore who spends how much, which data go where, and what happens when a provider is down. A gateway is one door with a guard: it knows who you are, how much you may, which models are allowed, and it writes it down. But it is also a place through which **everything** goes. So it must be boring, small, and there twice.

## When to use

- Several teams or programs, several models
- "Who spent 8,000 on Sunday?"
- A provider fails, and everything stands still
- Rules: these data only to these models
- One program, one model: **not**. An SDK and a limit at the provider are enough

## Safety first

| Free to do | Needs a yes |
|---|---|
| Designing, trying with test keys | All traffic over a new place |
| Reading reports with numbers | Storing contents of requests |
| | Keys of providers: put in by people, and not by an agent |

The gateway holds all keys. It is as valuable as the password store. Admin page not on the internet.

## Steps

### 1. What is it for?

Choose at most three for the beginning: keys and limits, cost for each team, fallback, rules for data. A gateway for everything gets ready never.

### 2. Which one?

See [decisions](references/decisions.md). In short: the service of your cloud, if all models come from there. LiteLLM or similar, if several makers. A function of your existing API gateway, if the team already runs it.

### 3. Which language does it speak?

The form of OpenAI is understood by most. **But**: special things (cache marks, thinking blocks, tools on the server) get lost in translation. So let the original forms through as well, without translating. Programs that need them use this way.

### 4. Who are you?

Each program its own key from the gateway, with owner, and end. Better: the login of the platform (identity of the pod, OIDC). In each call: `team`, `app`, `env`, and the user as a **number** without meaning.

### 5. Names instead of models

```
fast      -> small model of maker A
standard  -> middle model
strong    -> large model
private   -> only in our region, no storing
```

Programs ask for a name. Changing behind it is one line, **after** their test was green. And fixed versions for those that need them.

### 6. Limits that stop

For each key: requests and tokens by minute, and **money by day and month**. At 80%: message. At 100%: stop, with a clear text and whom to ask. Production and trials separated.

### 7. Fallback, only if it was tested

```
strong: maker A -> the same model through a cloud -> maker B
```

The same model at another place is easy. Another model answers differently: own test for it, and mark it in the log. Patience: after some seconds without a first word. After several errors, do not ask for 30 seconds. Repeat in **one** place only: gateway or SDK.

### 8. Rules for data

By name (`private`), and not by guessing what is in the text. A filter for card numbers and keys as a second net. It finds some, and never all.

### 9. Log

Always: who, model, version, tokens (new, cached, out), price, duration, state, request id of the maker. Contents: off. Only for some programs, with a reason, short, few readers.

### 10. There twice

Two copies, no state inside, limits in a small quick store. What if this store is gone? Decide: let through for 10 minutes, or stop. An emergency way without the gateway for the most important program. Tried.

### 11. Report

```
python3 scripts/usage_report.py calls.jsonl --prices prices.json --by team
```

Each Monday to the teams: cost, cost for each task, share from cache, errors, model. The strangest line is explained.

## Done when

- A key with a limit of 1 was used up, and it **stopped**
- Maker A was switched off in test, and programs went on
- The report fits to the bill of the makers within 3%
- Extra time by the gateway is measured: below about 20 ms

## Common mistakes

- Built first, asked later what for.
- One key for all teams.
- Fallback to another model that nobody tested.
- Contents of all requests in a log that 60 people read.
- A limit that only sends mails.
- Caching answers by meaning ("similar question"), and somebody gets the answer of another customer.

## Files

| Open | When |
|---|---|
| [references/decisions.md](references/decisions.md) | Which one, routing, cache, rules |
| [references/failures.md](references/failures.md) | Translation, double repeating, wrong numbers |
| [references/example.md](references/example.md) | 23 keys, and one Sunday |
| `scripts/usage_report.py` | Cost by team, model, program from a log file |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
