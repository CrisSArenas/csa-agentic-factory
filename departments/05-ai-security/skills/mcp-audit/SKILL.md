---
name: mcp-audit
description: "Checks an MCP server before your agent is connected to it. Use for every new server, after updates, and for servers you build yourself."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# MCP audit

## When to use

- Before connecting, after each update, and before you publish your own.

## Steps

1. Find the real source. Compare the name letter by letter.
2. Fix the version. Never run "latest" automatically.
3. Read the full text of each tool description and each answer example.
4. Scan the code with `factory scan`, and read what touches files, commands and the network.
5. Check the login and the rights. Whose token is used?
6. Connect it first with a test account and a fake secret.
7. Switch off the tools you do not need.
8. Save the tool list. Compare it after each update.

## Questions for a yes

- Do I know who runs it?
- Do I know where my data goes?
- Can I limit it to reading?
- Would I notice if a tool changed tomorrow?
- Can it stop working without stopping my business?

## Done when

- The decision, version and active tools are written down.
- The fake secret never left.

## Common mistakes

- Judging by the list of tool names only.
- Opening a local server to the whole network.
- Connecting ten servers, so that nobody knows which one did what.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
