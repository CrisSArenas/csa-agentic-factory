---
name: mcp-server
description: "Builds a safe and useful MCP server so that agents can use a system or data source. Use when several agents or apps need the same tools."
license: Apache-2.0
metadata:
  author: "Cristian Arenas"
  source: "https://github.com/CrisSArenas/csa-agentic-factory"
---

# MCP server

MCP is an open standard that connects agents to tools and data.

## When to use

- More than one agent or app needs the connection.
- For one script in one project, a simple command-line tool is easier.

## Steps

1. Read the current MCP specification and the docs of the official library for your language. Details change.
2. Choose 3 to 8 tools with the `tool-design` skill.
3. Choose the connection: local for one computer, HTTP for many users.
4. For HTTP, use real login for every user. Check where requests come from. Listen only on the local address unless it must be public.
5. Check rights for each call, for that user.
6. Mark tools honestly as read-only or dangerous.
7. Limit size, time and number of calls.
8. Test with the official inspector, then with a real agent.
9. Write what it can access, in plain words.

## Before you share it

- No secrets in code, logs or answers
- Tokens have the smallest rights that work
- Text from outside is marked as untrusted
- Fixed versions of all packages
- The `mcp-audit` skill passes

## Done when

- A real agent finishes three tasks with it.
- A user cannot reach another user's data. You tried.

## Common mistakes

- Copying each API call into a tool.
- One shared admin token for everybody.
- Changing what a tool does without changing its version.

---

*[CSA Agentic Factory](https://github.com/CrisSArenas/csa-agentic-factory) by Cristian Arenas. Copyright 2026. Keep this credit when you share or adapt it.*
