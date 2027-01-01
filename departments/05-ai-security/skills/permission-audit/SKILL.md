---
name: permission-audit
description: "Finds what agents, tokens, tools, hooks and automations may really do, compares it with what they used, and narrows it without stopping the work: list, effective rights, combinations, protection of the rules themselves, end dates, and a test that forbidden things fail. Use before an agent runs alone, for new tokens or MCP servers, after an incident, when allow lists have grown, or when nobody knows why a permission exists."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Permission audit

Rights grow. Nobody takes them away. Each "always allow", pressed when one was tired, stays for years. For an agent this is worse than for a person: it reads foreign text, it is quick, and it uses whatever it has. What it **may** is the upper limit of what can go wrong. So you do not ask "is it nice?", but: what could it do at worst with everything that it has, today, in combination?

## When to use

- Before an agent works without anybody watching
- New token, new tool, new server, new hook
- The list of allowed things is long, and nobody knows why
- After an incident

Rights of people in the cloud: `cloud-identity`. Finding the risks: `ai-threat-model`. A real wall: `sandbox-setup`. Foreign servers: `mcp-audit`.

## Safety first

| Free to do | Needs a yes |
|---|---|
| Listing, comparing, proposing | Each change to rights, also a narrower one: something could stop |
| Trying in a copy with forbidden things | Withdrawing tokens that are in use |

Values of tokens never appear in the list. Only name, place, last four signs.

## Steps

### 1. Who and what?

Agents, jobs, pipelines, apps. For each one: settings, tokens, servers, hooks, accounts. Also those in the home folder, and those set by the company. [Where to look](references/inventory.md).

### 2. What may it really do?

Not what the rule is called. `Bash(npm run *)` may run everything that stands in `package.json`, and the agent can write into `package.json`. So: everything.

### 3. What did it use?

Logs of the last 30 to 90 days. Allowed 74, used 11.

### 4. Combinations

Reads secrets **and** may use the network. Writes settings **and** is steered by them. Reads foreign text **and** may send.

### 5. Protect the rules

It may not change: its settings, hooks, rule files, pipelines, the list of fingerprints, its own limits. Otherwise all others are worth nothing.

### 6. Narrow

Away -> narrower -> with a question -> time limited. Exact commands, folders, addresses, one repository, reading only. [Narrowing](references/narrow.md).

### 7. Tokens

Own one for each agent. Few rights, an end date, can be withdrawn alone. Not the one of a person, not the one of an administrator.

### 8. Show it, ask

Before and after, with a reason for each line. Then change.

### 9. Try both

Normal work still succeeds. **And** the forbidden things fail: list of ten, really tried.

### 10. Next date

Each right has an owner and a reason. In three months again, takes half an hour then.

## Done when

- Each right has a reason, or is gone
- Ten forbidden things were tried and refused
- A normal job was finished
- The rules cannot be changed by the one whom they limit

## Common mistakes

- List of **forbidden** commands as a protection. There are always other spellings.
- File is locked for one tool, and another one reads it.
- Narrowed so far that people switch everything off.
- Forgot: old pipelines, tokens in the home folder, apps in the browser.
- A rule in the prompt: "only read".

## Files

| Open | When |
|---|---|
| [references/inventory.md](references/inventory.md) | Where rights hide |
| [references/narrow.md](references/narrow.md) | From wide to narrow, with examples |
| [references/failures.md](references/failures.md) | It no longer works, or it still goes through |
| [references/example.md](references/example.md) | 74 rules of a coding agent |

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
