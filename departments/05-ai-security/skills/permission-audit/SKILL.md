---
name: permission-audit
description: "Reduces what an agent can reach to what it really needs. Use before an agent works alone, when adding tools, and every few months."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# Permission audit

## When to use

- New agents, tokens, tools or automations.
- Nobody remembers why a permission was added.

## Steps

1. Collect the settings: agent permissions, tokens, MCP servers, hooks, automatic builds.
2. List for each one: what it can read, change, run and send.
3. Mark what was used in the last weeks.
4. Remove what was not used. Make the rest narrower.
5. Give every agent its own token, with an end date.
6. Protect the rules themselves. The agent must not change settings, hooks or its own instructions.
7. Show the new settings to the owner. Change them only after a yes.
8. Run a normal task, to see that the work still succeeds.

## Too wide, and better

| Too wide | Better |
|---|---|
| Any shell command | The exact test and build commands |
| The whole home folder | The project folder |
| Any website | A short list |
| A personal admin token | A token for one repository, read-only |
| Permission checks switched off | A sandbox and a list of allowed tools |

## Done when

- Each permission has a reason.
- A test task works, and a forbidden one is refused.

## Common mistakes

- Adding "allow always" when you are tired of questions.
- Forgetting tokens in old automations.
- Blocking a file for one tool while another tool can still read it.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
